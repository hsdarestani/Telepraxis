# Telepraxis presentation environment

Use synthetic cases only. The initial browser controls a 24 hour practice and can switch roles. In Profil, Praxis or System open Geräte verbinden. Choose a role and open the one time link within ten minutes in a different browser profile. Andere Geräte trennen revokes all guests. The patient and physician can exchange preset messages. Clinical signing, external services, claims and payments remain simulated. Never enter patient records. Local file mode remains standalone.

The API requires TP_MODE=synthetic and TP_ORIGIN. Run behind TLS with a same origin /api proxy. Use a private database directory. The standard library HTTP service and SQLite are presentation infrastructure only. Project architecture in 03 remains the target. An expired practice is cleaned up on a subsequent new session. No live medical identity, MFA or production retention guarantees.

## Repeatable checks

From the repository root with Python 3.11+, Playwright and Chromium, set PYTHONPATH=. and optionally CHROME to Chromium. Run:

    python tests/server_acceptance.py
    python tests/browser_test.py
    python tests/browser_test.py tests/presentation.py
    python tests/browser_test.py tests/workflows.py

Synthetic test evidence dated 2026-12-23. T02 partial role projection and practice isolation. T06 race with eight bookings and idempotent retry. T08 and T11 two distinct Chromium contexts through acceptance, room, message, document release and revocation. T13 synthetic payment and refund. T16 synthetic ticket. T18 Chromium viewport checks at 360, 375, 1024 and 1280 pixels. These are partial scenarios. No production signoff or integrated vendor pass. Public bundle and session smoke check [deployment](https://github.com/hsdarestani/beonmeet/actions/runs/51313037181).

## Shared tasks and practice controls

Use Vorgänge on the home screen. Choose a new case and confirm the decision. The responsible role sees an actionable item, while the originating role sees its status. Use the role chooser or a second profile with the appropriate invite. Test Laborauftrag as Arzt, Patientin and Arzt. Test Fragebogen veröffentlichen as Verwaltung, Arzt and Verwaltung. Calendar availability is under Arzt > Kalender. Claims are in Verwaltung > Finanzen after simulated practice handoff. Exported calendar files contain a fifteen minute alarm. No push notification service is implied.

Additional verification from the repository root with PYTHONPATH=. and Chromium:

    python tests/decisions.py
    python tests/browser_test.py tests/cases_browser.py

These exercise 16 role chains with synthetic decisions, schedule conflicts and billing stages. Document download requires a current version and unrevoked access at download time. A downloaded copy cannot be withdrawn. OTP delivery is visible in the synthetic inbox, so it does not establish real identity. The manifest and service worker target installed web use and do not cache medical records. No native device certification.

## Isolated examples

See [presenter instructions](ashkan.md) and [acceptance matrix](acceptance.md). An owner opens /?demo=P26 or selects an entry in Alle Funktionen. Each load creates a separate practice using a per-tab random identifier bound to the owner session. Browser preferences and drafts are held in memory during the example. Reset and exit request disposal. Abandoned practices expire after one hour. No external credentials are needed. Do not enter real information.

With the environment described above run

    python tests/groups.py
    python tests/browser_test.py tests/examples.py

The second suite opens every example in Chromium and performs an action with an asserted result. It also checks the refund across roles, reset, owner restoration, failed handoff and retry, and restricted synthetic file import. The first suite samples T01 through T22. T18 viewport coverage is in the browser suite. No independent audit, penetration test, medical review, native device testing or vendor certification is implied. The integration selector provides four outcomes per service. Some checks are status simulations only. It is not a protocol implementation.
