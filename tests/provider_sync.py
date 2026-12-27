"""Offline conformance fixtures. No provider network, credentials or patient records."""
import hashlib
import hmac
import json
import os
import sqlite3
import tempfile
import time
from contextlib import closing
from uuid import uuid5, NAMESPACE_URL
from unittest.mock import patch
from urllib.parse import parse_qs, urlsplit

import server as app
from integration_runtime import (ConfigurationError, IntegrationRuntimeError, ProviderClient,
    ProviderConfig, ProviderResponseError, SandboxApproval, WebhookVerificationError)
from provider_contracts import MeetOne, fhir_capabilities, instant, validate_fcm

START = "2026-01-01T10:00:00Z"
END = "2026-01-01T11:00:00Z"
ROOM = "c48c296c-2eca-4c72-a97e-8ec8f4077840"
SECOND = "c48c296c-2eca-4c72-a97e-8ec8f4077841"
ORIGIN = "https://tenant.meetone.io"


def config(provider="meetone", origin=ORIGIN):
    prefix="TP_PROVIDER_"+provider.upper()+"_"
    return ProviderConfig.from_env(provider,{"TP_ENV":"sandbox", prefix+"BASE_URL":origin,
        prefix+"TENANT":"tenant",prefix+"TOKEN":"fixture"})


def denied(fn, error=IntegrationRuntimeError):
    try:
        fn()
    except error:
        return
    raise AssertionError("Unexpected success")


def reply(body, **headers):
    return 200, headers, json.dumps(body).encode()


def guard():
    denied(lambda:config(origin="https://other.meetone.io"),ConfigurationError)
    denied(lambda:ProviderClient(config()).request("GET","/api/rooms",operation="room.lookup"),ConfigurationError)
    grant=SandboxApproval("meetone","tenant",ORIGIN,frozenset({"room.read"}),time.time()+60,"fixture")
    with patch.dict(os.environ,TP_MODE="synthetic"):
        denied(lambda:grant.check(config(),"room.read"),ConfigurationError)
    with patch.dict(os.environ,TP_MODE="sandbox"):
        grant.check(config(),"room.read")
        denied(lambda:grant.check(config(),"room.create"),ConfigurationError)
        with patch("time.time",return_value=grant.expires_at):
            denied(lambda:grant.check(config(),"room.read"),ConfigurationError)
    denied(lambda:ProviderClient(config(),transport=lambda *a:(200,{},b'{"v":NaN}')).request("GET","/api/rooms"),ProviderResponseError)


def rooms():
    calls=[]
    def exchange(method,url,payload,key,timeout):
        calls.append(method)
        room={"public_id":ROOM,"status":"started","access_token":"drop"}
        if method=="POST":
            assert payload["external_id"]==key and payload["scheduled_at"]==instant(START)
            raise TimeoutError()
        if method=="PUT":
            assert url.endswith("/"+ROOM+"/close")
            return 204,{},b""
        if "?" not in url:
            return reply(dict(room,status="closed"))
        external=parse_qs(urlsplit(url).query)["external_id"][0]
        return reply({"rooms":[dict(room,external_id=external)] if len(calls)>1 else []})
    client=ProviderClient(config(),transport=exchange)
    api=MeetOne(client,"practice")
    assert api.scope!=MeetOne(client,"other").scope
    for _ in range(2):
        assert api.ensure_room("case",START)==dict(public_id=ROOM,status="started")
    assert calls==["GET","POST","GET","GET"]
    assert api.close_room(ROOM)==dict(public_id=ROOM,status="closed")
    denied(lambda:api.room("unbound"))
    return api.scope


def appointments(db):
    item=dict(id=ROOM,status="confirmed",scheduled_at=START,updated_at=START,notes="drop")
    state=["two"]
    def exchange(method,url,*args):
        assert method=="GET" and url.startswith(ORIGIN+"/api/v1/appointments?")
        query=parse_qs(urlsplit(url).query)
        if state[0]=="two":
            if "page" not in query:
                return reply({"data":[item]},Link='<'+url+'&page=2>; rel="next"')
            return reply({"data":[dict(item,status="cancelled",updated_at=END)]})
        assert query["updated_since"]==[instant(END)]
        if state[0]=="redirect":
            return reply({"data":[]},Link='<https://other.example/appointments>; rel="next"')
        if state[0]=="loop":
            return reply({"data":[]},Link='<'+url.split("&page=")[0]+'&page=2>; rel="next"')
        if state[0]=="conflict":
            return reply({"data":[dict(item,id=SECOND),dict(item,updated_at=END)]})
        return reply({"data":[item]})
    client=ProviderClient(config(),transport=exchange)
    api=MeetOne(client,"practice")
    assert api.sync(db,START)==dict(pages=2,received=2,changed=2,watermark=instant(END))
    for phase in ("redirect","loop","conflict"):
        state[0]=phase
        denied(lambda:api.sync(db,START))
    state[0]="stale"
    assert not api.sync(db,START)["changed"]
    rows=db.execute("select body from provider_shadow where kind='appointment'").fetchall()
    assert len(rows)==1 and "cancelled" in rows[0][0] and "drop" not in rows[0][0]


def events(db,scope):
    now=1700000000
    def send(rid,event,stamp,secret="fixture"):
        body=json.dumps(dict(event=event,occurred_at=stamp,
            payload=dict(public_id=ROOM,participants=[dict(access_token="drop")]))).encode()
        digest=hmac.new(b"fixture",str(now).encode()+b"."+body,hashlib.sha256).hexdigest()
        headers={"X-Webhook-Timestamp":str(now),"X-Webhook-Signature-256":"sha256="+digest,"X-Request-ID":str(uuid5(NAMESPACE_URL,rid))}
        return app.receive_meetone_event(db,scope,headers,body,secret,now)
    assert not send("evt","room.closed",END)["duplicate"]
    assert send("evt","room.closed",END)["duplicate"]
    denied(lambda:send("evt","room.created",START),WebhookVerificationError)
    denied(lambda:send("evt2","room.closed",END,"bad"),WebhookVerificationError)
    denied(lambda:send("evt3","unmapped",END),WebhookVerificationError)
    send("earlier","room.created",START)
    send("conflict","room.reopened",END)
    assert app.consume_room_events(db,"other",now)==0
    assert app.consume_room_events(db,scope,now)==1
    assert app.consume_room_events(db,scope,now)==0
    rows=db.execute("select status,payload from integration_outbox").fetchall()
    assert len(rows)==3 and "drop" not in str(rows) and sum(st=="needs_review" for st,_ in rows)==1
    assert "closed" in db.execute("select body from provider_shadow where kind='room'").fetchone()[0]


    send("booking","appointment.reschedule",END)
    db.commit()
    calls=[]
    def exchange(method,url,*args):
        assert not db.in_transaction and method=="GET" and url.endswith("/api/v1/appointments/"+ROOM)
        calls.append(url)
        if len(calls)<=2:return 503,{},b"{}"
        return reply(dict(id=ROOM,status="completed",scheduled_at=START,updated_at="2026-01-02T00:00:00Z",
                          patient_email="drop"))
    client=MeetOne(ProviderClient(config(),transport=exchange,sleep=lambda _:None,
                    policy=app.RetryPolicy(max_attempts=2)),"practice")
    assert app.sync_appointment_event(db,client,now)=="queued"
    assert app.sync_appointment_event(db,client,now+1)=="idle"
    assert app.sync_appointment_event(db,client,now+3)=="succeeded"
    assert app.sync_appointment_event(db,client,now+4)=="idle"
    state=db.execute("select body from provider_shadow where kind='appointment'").fetchone()[0]
    assert "completed" in state and "drop" not in state


def discovery():
    def metadata(method,url,*args):
        assert method=="GET" and url.endswith("/fhir/metadata")
        return reply(dict(resourceType="CapabilityStatement",fhirVersion="4.0.1",
            rest=[dict(mode="server",resource=[dict(type="Encounter",interaction=[dict(code="read")])])]))
    assert fhir_capabilities(ProviderClient(config("fhir","https://example.org/fhir"),transport=metadata))=={"Encounter":["read"]}
    def validate(method,url,body,*args):
        assert method=="POST" and url.endswith("/v1/projects/tenant/messages:send")
        assert body["validate_only"] is True and set(body["message"])=={"notification","token"}
        return reply({})
    client=ProviderClient(config("fcm","https://fcm.googleapis.com"),transport=validate)
    denied(lambda:validate_fcm(client,"tenant","token",consent=False))
    assert validate_fcm(client,"tenant","token",consent=True)=={"validated":True,"delivered":False}


def clearing(db):
    data=app.fresh()
    for key in data["integrations"]:
        for action in ("test","enable"):
            app.apply(data,2,dict(op="integration",integration=key,action=action))
    assert len(data["integrations"])==18
    def failed(key,status):
        rid=app.queue_outbox(db,"p","pvs","INDAMED",{"record":"visit"},key,100,status=status)
        if status=="queued":
            app.retry_outbox(db,"p",rid,100,error="error")
        return rid
    def check(now):
        app.reconcile_outbox(db,"p",data,"pvs",now,True)
        return data["integrations"]["pvs"]["counts"]
    original=failed("retry","queued")
    failed("uncertain","needs_review")
    assert check(101)==dict(queued=1,needs_review=1)
    assert check(102)==dict(recovered=1,needs_review=1)
    failed("end","queued")
    data["jobs"]={"1":dict(status="error")}
    for now in range(200,1000,100):
        counts=check(now)
    assert counts==dict(recovered=1,dead_letter=1,needs_review=1)
    assert db.execute("select count(*) from integration_attempts where request_id=?",(original,)).fetchone()==(1,)
    assert db.execute("select max(attempts) from integration_outbox").fetchone()==(5,)
    assert data["integrations"]["pvs"]["health"]=="degraded"


if __name__=="__main__":
    guard()
    scope=rooms()
    discovery()
    with tempfile.TemporaryDirectory() as tmp:
        app.DB=tmp+"/contracts.db"
        app.init()
        with closing(sqlite3.connect(app.DB)) as db,db:
            appointments(db)
            db.execute("begin immediate")
            events(db,scope)
            clearing(db)
    print("Room timeout reconciliation, signed receipts, incremental sync, scoped approvals, FHIR discovery, validation-only FCM and bounded outbox retry passed")
