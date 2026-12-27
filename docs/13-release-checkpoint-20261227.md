# Telepraxis release checkpoint — 2026-12-27

This checkpoint records the product-maturity implementation, protected acceptance and live deployment completed on 2026-12-27. It is an evidence record for the next execution session. It does not claim external provider connectivity, clinical production approval or regulatory compliance.

## Deployed revisions

| Item | Revision |
|---|---|
| Baseline production source | `b53457977d918743d774e84f3003f3f6b52982df` |
| Product-maturity merge | `7a35bdf13f75f0904279b51ea106300f46bd2e0d` |
| Product-maturity pull request | [Telepraxis PR #3](https://github.com/hsdarestani/Telepraxis/pull/3) |
| Protected acceptance run | Telepraxis `52151695706`, run 50 |
| Deployment workflow run | beonmeet `52152753828`, run 19 |
| Deployment branch commit | `a35fa48568bb38f4adf5f47f4f1f000a25b13a01` |
| Live source revision | `7a35bdf13f75f0904279b51ea106300f46bd2e0d` |

The live `/revision.json` matches the deployed `index.html`, `server.py`, service unit and static assets by Git blob hash. The deployment workflow verified the public index, revision manifest, service endpoint, TLS endpoint and all live journey checks before completing successfully.

## Implemented scope

- Persistent, administration-only Integration Center with 18 provider-neutral registry entries.
- Accurate synthetic-only states, health checks, activation/deactivation of simulators, reconciliation and role isolation.
- Shared simulator adapter contract with success, pending, rejection, error, timeout, duplicate and conflict scenarios.
- Reusable visual tokens and layout rules documented in [12-design-system.md](12-design-system.md).
- 69-row maturity matrix in [10-product-maturity.md](10-product-maturity.md) and [product-maturity.json](product-maturity.json).
- Owner-facing provider handover register in [11-external-dependency-register.md](11-external-dependency-register.md).
- Protected browser acceptance for 320, 390, 768 and 1280 pixel viewports, plus the existing 390, 768 and 1440 live journey matrix.

## Browser evidence

Before the release, the live desktop patient shell showed the existing dashboard and role-specific navigation. After the release, the administration System page shows a composed dark teal Integration Center hero, summary metrics, category filter, 18 cards, explicit `Keine Live-Verbindung aktiviert` status and simulator controls. A live `Simulator prüfen` action changed the first card to `Simulator geprüft`, set the health metric to 1, and remained present after a full reload and role re-entry. Selecting `Video` reduced the visible cards to exactly one. No horizontal overflow was observed by the protected responsive checks.

## Verification results

- Telepraxis protected CI run 50: all `normal-clinical` and browser jobs passed, including presentation compatibility, integration contract tests and product-maturity acceptance.
- beonmeet protected deployment run 19: publish, hash verification, service restart, public TLS/content checks and Chromium live journeys passed.
- Local Python syntax and clinical, decision, finance, lifecycle, practice-organization, server-acceptance and integration suites passed.
- Local browser execution was unavailable because this environment's Chromium wrapper points to a missing executable. The same browser suites passed on the protected GitHub runner and against the live deployment.

## Next executable step

When provider contracts, credentials, certificates, scopes, callback URLs and approvals become available, use [11-external-dependency-register.md](11-external-dependency-register.md). Configure one adapter in sandbox mode, run its contract and end-to-end acceptance, record the connection health evidence, then promote through a separate reviewed release. Keep all unverified providers disabled and synthetic-only.
