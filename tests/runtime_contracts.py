"""Contract tests for the provider-neutral runtime boundary."""

import hashlib
import hmac
import json
import sqlite3
import tempfile
import time

import server as app

from integration_runtime import (
    ConfigurationError,
    IntegrationRuntimeError,
    ProviderClient,
    ProviderConfig,
    ProviderResponseError,
    RetryPolicy,
    WebhookVerificationError,
    classify_http_failure,
    idempotency_key,
    meetone_room_contract,
    validate_json_payload,
    verify_webhook_signature,
)


def main():
    env = {
        "TP_ENV": "sandbox",
        "TP_PROVIDER_MEETONE_BASE_URL": "https://tenant.meetone.io",
        "TP_PROVIDER_MEETONE_TOKEN": "secret-token",
        "TP_PROVIDER_MEETONE_WEBHOOK_SECRET": "webhook-secret",
        "TP_PROVIDER_MEETONE_TENANT": "tenant",
    }
    config = ProviderConfig.from_env("meetone", env)
    assert config.configured and config.webhook_configured
    public = config.public_status()
    assert public == {
        "environment": "sandbox",
        "configured": True,
        "webhookConfigured": True,
        "transport": "https-json",
        "tenantConfigured": True,
    }
    assert "secret-token" not in repr(config) and "webhook-secret" not in repr(config)
    assert "secret-token" not in json.dumps(public)
    try:
        ProviderConfig.from_env(
            "meetone",
            {
                "TP_ENV": "production",
                "TP_PROVIDER_MEETONE_BASE_URL": "http://tenant.meetone.io",
                "TP_PROVIDER_MEETONE_TOKEN": "secret-token",
                "TP_PROVIDER_MEETONE_TENANT": "tenant",
            },
        )
        raise AssertionError("production HTTP configuration was accepted")
    except ConfigurationError:
        pass
    assert ProviderConfig.from_env("meetone", {}).public_status()["configured"] is False
    assert idempotency_key("MeetOne", "room.create", "request-1") == idempotency_key("meetone", "room.create", "request-1")
    assert idempotency_key("meetone", "room.create", "request-1") != idempotency_key("meetone", "room.create", "request-2")

    body = b'{"event":"room.closed","payload":{"public_id":"room-1"}}'
    timestamp = "1700000000"
    signed = timestamp.encode() + b"." + body
    signature = "sha256=" + hmac.new(b"webhook-secret", signed, hashlib.sha256).hexdigest()
    seen = set()
    assert verify_webhook_signature(body, timestamp, signature, "webhook-secret", now=1700000000, request_id="evt-1", seen_request_ids=seen)
    seen.add("evt-1")
    try:
        verify_webhook_signature(body, timestamp, signature, "webhook-secret", now=1700000000, request_id="evt-1", seen_request_ids=seen)
        raise AssertionError("duplicate webhook was accepted")
    except WebhookVerificationError:
        pass
    try:
        verify_webhook_signature(body, timestamp, signature, "wrong", now=1700000000)
        raise AssertionError("invalid webhook signature was accepted")
    except WebhookVerificationError:
        pass
    try:
        verify_webhook_signature(body, timestamp, signature, "webhook-secret", now=1700001000)
        raise AssertionError("stale webhook was accepted")
    except WebhookVerificationError:
        pass

    assert validate_json_payload({"public_id": "room-1"}, required=("public_id",))['public_id'] == "room-1"
    try:
        validate_json_payload({}, required=("public_id",))
        raise AssertionError("missing provider field was accepted")
    except IntegrationRuntimeError:
        pass
    assert meetone_room_contract({"public_id": "room-1", "status": "active", "access_token": "secret"}) == {"public_id": "room-1", "status": "active"}

    assert classify_http_failure(429, {"Retry-After": "7"}).retryable
    assert classify_http_failure(429, {"Retry-After": "7"}).retry_after == 7
    assert not classify_http_failure(400).retryable
    assert RetryPolicy().delay(3) == 8

    calls, delays = [], []

    def transport(method, url, payload, key, timeout):
        calls.append((method, url, payload, key, timeout))
        if len(calls) == 1:
            return 503, {}, b'{"error":"busy"}'
        return 200, {}, b'{"public_id":"room-1","status":"active"}'

    client = ProviderClient(config, policy=RetryPolicy(max_attempts=2), transport=transport, sleep=delays.append)
    result = client.request("POST", "/api/rooms", {"name": "Room 1"}, idempotency=idempotency_key("meetone", "room.create", "request-1"))
    assert result["public_id"] == "room-1" and len(calls) == 2
    assert calls[0][3] == calls[1][3] and delays == [2]
    try:
        client.request("POST", "/api/rooms", {"name": "Room 1"})
        raise AssertionError("unkeyed write was accepted")
    except IntegrationRuntimeError:
        pass
    try:
        ProviderClient(ProviderConfig.from_env("meetone", {}), transport=transport).request("GET", "/api/rooms")
        raise AssertionError("unconfigured provider was called")
    except ConfigurationError:
        pass
    try:
        raise ProviderResponseError(400, "bad", retryable=False)
    except ProviderResponseError as error:
        assert error.status == 400

    with tempfile.TemporaryDirectory() as directory:
        old_db = app.DB
        app.DB = directory + "/runtime.db"
        app.init()
        try:
            with sqlite3.connect(app.DB) as connection:
                connection.execute("begin immediate")
                accepted = app.process_integration_webhook(
                    connection,
                    "synthetic-practice",
                    "meetone",
                    "event-1",
                    timestamp,
                    signature,
                    body,
                    "webhook-secret",
                    now=1700000000,
                )
                assert accepted == {"accepted": True, "duplicate": False, "requestId": "event-1"}
                row = connection.execute(
                    "select provider,operation,status from integration_outbox"
                ).fetchone()
                assert row == ("meetone", "webhook.event", "queued")
                webhook_key = idempotency_key(
                    "meetone", "webhook.event", "webhook:meetone:event-1"
                )
                assert app.retry_outbox(
                    connection,
                    "synthetic-practice",
                    webhook_key,
                    1700000000,
                    policy=RetryPolicy(max_attempts=2, base_seconds=1),
                    error="temporary",
                ) == "queued"
                assert app.retry_outbox(
                    connection,
                    "synthetic-practice",
                    webhook_key,
                    1700000000,
                    policy=RetryPolicy(max_attempts=2, base_seconds=1),
                    error="permanent",
                ) == "dead_letter"
                assert connection.execute(
                    "select count(*) from integration_webhook_receipts"
                ).fetchone()[0] == 1
                try:
                    app.process_integration_webhook(
                        connection,
                        "synthetic-practice",
                        "meetone",
                        "event-1",
                        timestamp,
                        signature,
                        body,
                        "webhook-secret",
                        now=1700000000,
                    )
                    raise AssertionError("duplicate webhook was accepted by the receipt store")
                except WebhookVerificationError:
                    pass
        finally:
            app.DB = old_db
    print("Provider configuration, webhook verification, idempotency, retry and MeetOne room contracts passed")


if __name__ == "__main__":
    main()
