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

## Continuation handover verification

The continuation worker verified the repository and deployment state before making changes.

| Item | Verified state |
|---|---|
| Repository main at handover | `2a1a34e1a0ddf21f144ed63757ce158fee9e2a95` |
| Continuation branch | `continuation/product-maturity-20261227` |
| Continuation branch head | `1d88072` (`c489d63`, `530218c`, `1d88072`) |
| PR #5 | Merged at `2a1a34e1a0ddf21f144ed63757ce158fee9e2a95` |
| Latest Telepraxis protected CI | Run `52154894405`, successful on PR #5 revision |
| Public `/revision.json` at inspection | `7a35bdf13f75f0904279b51ea106300f46bd2e0d` |
| Deployment conclusion | PR #5 was merged and accepted by source CI, but its final revision was not deployed to the public service. The live service still reports the PR #3 revision. |
| Local browser conclusion | Chromium installation is blocked by the executor network policy and the supplied `/usr/bin/chromium` wrapper targets a missing binary. Browser screenshots and interactions therefore remain protected-runner evidence. |

## Continuation work recorded

- Added `integration_runtime.py` with environment-scoped provider configuration, secret-safe status, HTTPS and tenant validation, bearer transport, payload validation, retry classification, stable idempotency keys, MeetOne room response filtering and signed webhook verification.
- Connected `server.py` synthetic dispatches to `integration_outbox` and added durable webhook receipts through `process_integration_webhook(...)`. No provider is activated and no secret is returned to the browser.
- Added the PWA shell metadata, generated brand icons, install prompt handling and responsive Integration Center metadata.
- Added `tests/runtime_contracts.py` and `tests/accessibility.py`. The latter covers 320, 390, 768, 1024 and 1440 CSS widths when Chromium is available.
- Updated the capability matrix, feature parity scope note, design-system review sizes and external dependency estimates with specific continuation evidence.

## Continuation verification

The local Python suites for server acceptance, accounts, lifecycle, decisions, groups, finance, clinical, practice organization, integrations and provider runtime contracts pass after these changes. `py_compile` and the service JavaScript syntax check pass. The protected browser workflow still needs to run on the continuation revision because the local executor cannot launch Chromium. The next executable release action is to push this branch through the repository's existing protected pull request and deployment process, then re-check `/revision.json` and all live journeys. No final production deployment is claimed in this checkpoint.

## PR 6 recovery

Run 52159281012, job 161288150108 failed in tests/accounts.py line 23. Registration committed the account but omitted the projected state from its response. The dialog suppressed polling. The registration response now includes the patient projection and committed revision, which accountAction ingests without placing credentials in practice state. Doctor and administration projections exclude the account. Reset preserves its link to the persisted credentials. Server acceptance and the two-context account test passed locally in Chromium 149, including a full reload, credential rotation and remote revocation.

Service startup under isolated Python now resolves sibling modules from the installed application directory. Release must include integration_runtime.py and both PNG icons, including install and hash checks. Next verify protected PR and main runs, publish via beonmeet telepraxis-static and record public verification. Continue with all-role visual and domain review after this baseline. Synthetic mode remains mandatory.

## Baseline published, next branch underway

PR #6 passed [PR CI](https://github.com/hsdarestani/Telepraxis/actions/runs/52162107327) and merged at `980c734` including PR #5. [Main CI](https://github.com/hsdarestani/Telepraxis/actions/runs/52162516131) passed. [Publish](https://github.com/hsdarestani/beonmeet/actions/runs/52162921239) verified the deployed hashes and public manifest but Playwright's eval-based polling conflicted with the live CSP. The source and release suites now share deadline-bounded page.evaluate polling. Keep the site CSP enforced. The browser test runner now uses __main__ so accessibility and product_maturity actually execute. Both and accounts passed locally with the public CSP plus the local font allowance.

The next branch is `maturity/workflows-and-reconciliation`. Captured 264 baseline renders in Chromium 149 (69 isolated routes and 19 normal screens at three sizes). Shared styling, calendar and appointment controls, dashboard data, forms and account grouping revised. Ship manrope.woff2 and OFL with a same-origin font directive in the next package. Remaining work includes scoped persistence, ledger, outbox reconciliation, verified provider mappings, new tests, visual comparison and final deployment.

## Second implementation checkpoint

[Baseline public acceptance](https://github.com/hsdarestani/beonmeet/actions/runs/52163382317) succeeded at source 980c734, deployment 77eea7e. The release includes the full account reload and navigation test with CSP intact. No other release has been requested yet.

The next branch now has scoped questionnaire and encounter drafts, version checks, settlement snapshots, membership revocation, queued delivery diagnostics, sandbox guards, provider-specific contracts, a public-only shell cache and regression tests. Local Chromium checked persisted drafts, offline reconnection and the same 264 renders after the changes. One long German label in the 390 px case picker needed a single-column layout. Provider tests use injected fixtures. No callback route, provider account, network access or clinical permission has been enabled.

Next finish the visual evidence, capability matrix and dependency register. Use ordinary PR and main acceptance, then publish the accepted main through beonmeet. Package provider_contracts.py alongside integration_runtime.py, manrope.woff2 and Manrope-LICENSE.txt, allow same-origin fonts in the CSP and include tests/wait_state.py in the live test bundle. Check revision.json, public resource hashes, actual font load, reconnect, role isolation, drafts and ordinary journeys.

## Domain and visual review

Source checkpoint ace6ff5 is on the continuation branch. This pass also binds replay keys to request contents, enforces configured specialty and payer decisions, separates invoice review from actual refunds, removes misleading doctor payment data, and publishes versioned synthetic regional and incident notices. Server and normal clinical tests cover replays, administrative decisions, dispute review and notice persistence. [Visual evidence](14-visual-review.md) includes all roles at three sizes. The matrix and provider register are the final documentation steps before PR acceptance.

## Release candidate

Source checkpoint 59c984f contains the role comparisons and workflow changes. This candidate completes the [69-row evidence matrix](10-product-maturity.md), [18-route implementation register](11-external-dependency-register.md) and signed scheduling refresh. The generator verifies every ID and test path and the protected workflow checks for drift. All 264 final route captures passed local Chromium page and control overflow checks. Contract tests use injected responses. This release intentionally keeps synthetic-only server startup and offline access limited to public assets.

The follow-up pull request on `maturity/workflows-and-reconciliation` is the release record. Its description will record the accepted main SHA, deployment workflow, public verification and evidence. Check that record before dispatching any future deployment.
