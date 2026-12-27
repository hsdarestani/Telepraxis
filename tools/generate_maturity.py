"""Generate reproducible, reviewed capability evidence without guessing from dependency names."""
from collections import Counter
import json
from pathlib import Path
import re

root = Path(__file__).resolve().parents[1]
docs = root / "docs"
# ID, level, executable checks, observed implementation, remaining acceptance
review = """
P01|2|accounts pwa|Registration returns the persisted patient and revision. Chromium restarts the public PWA shell offline and reconnects to the same session.|Real contact delivery, physical iOS and Android install tests and separate native clients
P02|4|accounts server_acceptance|Recovery rotates both credentials and revokes patient sessions. A second browser loses access after device removal.|Production identity, account lifecycle beyond the synthetic expiry and security review
P03|4|lifecycle normal_clinical|Changing contact and insurance aliases preserves one patient member ID. A changed identifier invalidates prior evidence.|Reconcile identifiers against the selected PVS
P04|3|lifecycle normal_workflows|The clinician confirms one of three evidence routes. Rejection, resubmission and admin redaction are exercised.|Payer acceptance, proof source and retention policy
P05|4|lifecycle persistence|Server pricing covers all three payer choices. An effective administrator denial blocks booking and survives patient rechecks.|Contracted fee schedule and live eligibility responses
P06|4|lifecycle decisions|Guardian decisions gate dependent booking and record visibility. Reapproval restores the same member ID.|Real guardianship verification and revocation policy
P07|2|examples normal_clinical|Search filters treatment cards, shows no matches and respects the published offer. The booking page displays safety guidance.|Clinical review of the catalog and copy
P08|2|examples drafts_browser|Consent creates a consultation request. Documents appear only after a separate clinician release.|Indication and service authorization by the practice
P09|4|drafts_browser persistence lifecycle|A revisioned intake draft survives reload. Stale questionnaire versions, incomplete answers and missing consent are rejected.|Clinical questionnaire approval and real-data retention
P10|3|lifecycle normal_clinical|Only exact synthetic samples pass. A receipt binds the PDF or PNG to booking and a scoped clinician can retrieve the same bytes.|Isolated scanning, quarantine infrastructure and storage approval before arbitrary uploads
P11|4|server_acceptance lifecycle|SQLite serializes booking, rejects occupied slots and converts Berlin wall time across seasonal changes.|External calendar conflict and cancellation acknowledgment
P12|4|lifecycle normal_clinical|A bounded specialty queue uses creation time and sequence for ties. Polling reroutes and ultimately expires unanswered requests.|Staffed capacity and measured wait estimates
P13|2|workflows lifecycle|Acceptance, manual reassignment and decline reasons persist. A queue timeout records a timeline entry.|Real clinician directory and independent assignment authority
P14|3|examples browser_test|Calendar export contains an alarm. Session-scoped room signaling expires and the browser checks media access.|Approved reminder delivery, physical device checks and certified join URL
P15|3|browser_test provider_sync|Two browsers exchange synthetic media. A separate room client looks up timed-out writes and reads back the provider state after close.|Certified operating scope, test tenant, secure join and provider acceptance
P16|4|browser_test groups|Bidirectional text is escaped. Chromium checks audio packets in both directions, mute, disconnect and audio-only reconnection.|Communication policy, hosting and approved media service
P17|4|server_acceptance lifecycle|Conflicting changes are rejected. Cancellation preserves a timeline and allows the separate refund path.|External appointment and payment reconciliation
P18|4|lifecycle normal_clinical|Patient download checks the document number, member and current version. Withdrawals block retrieval and downloads are audited.|Authoritative archive and validated document format
P19|4|normal_clinical clinical|GKV selection, clinician release, simulated dispatch and an explicitly invalid sample prescription are exercised.|Authorized TI route, identity, signature and task status
P20|4|normal_clinical lifecycle|Private billing produces a separate prescription label and a versioned sample document after review.|Approved private prescription route and signature
P21|4|normal_clinical groups|Release includes a synthetic AU and dispatch contract. Download checks the released version.|Approved eAU, KIM transport and delivery receipt
P22|4|normal_clinical examples|Clinician review records a referral and disposition. Patient opens the released sample and can start follow-up.|PVS filing, signature and practice-approved referral process
P23|4|lifecycle normal_clinical|Local redemption requires consent and the signed unexpired version. Duplicate redemption is rejected.|Approved token route and pharmacy confirmation
P24|4|lifecycle normal_clinical|Mail-order selection persists an order reference. Cancellation, reissue and timed synthetic status updates are tested.|Partner handoff, delivery callback and cancellation terms
P25|4|normal_clinical persistence|Invoice charge, immutable event references and patient dispute review survive reload. A payment request alone moves no money.|Hosted checkout, invoicing and processor reconciliation
P26|4|server_acceptance persistence|Refund request and administrator approval are separate. Replays produce one net reversal. Wrong-role and stale requests fail.|Processor refund and settlement evidence
P27|3|groups normal_workflows|Enrollment follows a three-role decision and is hidden outside the effective window. Denial clears entitlement.|Executed payer rules and authoritative eligibility
P28|2|server_acceptance workflows|Numbered support histories record request, assignment, resolution and acknowledgement. Clinicians cannot see tickets.|Operational escalation and support policy
P29|2|normal_workflows normal_clinical|The patient downloads their projected data. Correction and retention requests track decisions and objections.|Approved identity checks, retention, erasure and response process
P30|2|accessibility examples|German UI, font scaling, skip link, focus targets, accessible labels and current navigation are checked at five widths.|Assistive technology and physical device review, localization review
P31|2|examples persistence|Specialty selection persists. Configured clinician scope restricts bookings and acceptance.|Verified professional directory and real specialty coverage
D01|3|groups normal_workflows persistence|A credential review has separate actors. An expired or rejected credential prevents new assignments.|Authoritative professional registry and KV verification
D02|3|normal_workflows persistence|Practice membership is approved in stages. Revocation invalidates sessions and outstanding invitations.|Real organization membership mapping and identity proof
D03|3|normal_clinical server_acceptance|Synthetic one-time codes expire and are attempt-limited. Scoped sessions cannot change their role.|Independent second factor, enrollment, recovery and identity service
D04|4|decisions server_acceptance|Quarter-hour schedule edits preserve booked intervals and reject unauthorized changes.|Practice calendar synchronization and external conflicts
D05|2|examples lifecycle|Clinicians can inspect requests, accept or decline with a reason. Timeline and queue checks prevent invalid states.|Clinical assignment and escalation policy
D06|3|lifecycle normal_clinical|Manual proof selection is checked before starting a visit and independent evidence review survives reload.|Evidence policy and insurer verification
D07|3|browser_test provider_sync|The signaling service restricts access to the verified visit. Separate MeetOne fixtures exercise create recovery and close.|Certified provider, device denial and live fallback review
D08|3|normal_clinical lifecycle|Intake and sample files are available to the treating role. Retrieval checks scope and records access.|Approved PVS history and real attachment pipeline
D09|4|persistence drafts_browser clinical|Draft findings and diagnoses persist for the clinician only. Stale sign-off fails and amendments preserve prior versions.|Authoritative PVS record and qualified signature where required
D10|4|drafts_browser clinical|Prescription selection is retained in a private draft. Signing, correction and simulated rejection are tested.|Approved signing and prescribing service
D11|4|examples normal_clinical|Clinician chooses AU and referral details, reviews them and releases the chosen documents to the patient.|Practice policy, PVS and KIM acknowledgment
D12|2|lifecycle examples|Disposition including in-person escalation is saved with the signed encounter and shown in follow-up.|Clinical review and monitored escalation service
D13|3|examples normal_clinical|Coding choices are stored at completion. Billing requires release, handoff and a valid claim transition.|Current EBM and GOÄ mappings plus payer validation
D14|4|examples groups clinical|Synthetic PVS handoff persists success or fails without applying the mutation. Repeated handoff is rejected.|Accepted export file, transport, acknowledgment and clearing
D15|2|normal_clinical persistence|The doctor downloads a case statement with claim status and sees aggregate settlement. Private payment details stay hidden.|Contracted fees, individual earnings and settlement statements
D16|2|normal_workflows decisions|Invitation acceptance or refusal is scoped to the doctor and patient workflow.|Real recipient verification and external invitation delivery
D17|2|persistence normal_clinical|Booking can be paused. Revocation invalidates doctor sessions, signaling and invitations. Regrant needs a new session.|Staffed handoff for active cases and identity provider revocation
A01|2|normal_workflows practice_org|Organization verification and practice membership are persisted within isolated synthetic workspaces.|Verified organization onboarding and multi-site directory
A02|4|lifecycle persistence|Reception is limited to schedule data. Doctor and reception grants can be withdrawn without reviving old sessions.|Enterprise directory, access review and audit sign-off
A03|2|normal_clinical examples|Queue filters operate on current visits and aggregates. Administration receives a restricted record projection.|Operational capacity baseline and alert thresholds
A04|4|lifecycle normal_workflows|A clinician reviews the questionnaire before publication. Version conflicts and unapproved changes are rejected.|Clinical sign-off on real content
A05|3|groups lifecycle|Credential denial and expiry stop assignments. A new approved review enables the synthetic route.|Independent verification and renewal monitoring
A06|2|workflows server_acceptance|A scoped support queue records take-over and resolution with a ticket history and limited topics.|Support staffing, response targets and privacy approval
A07|4|persistence normal_clinical|Capture, refund, dispute resolution, claim rejection and resubmission feed settlement checks. Mismatches remain visible.|Provider statement matching and practice finance review
A08|4|integrations provider_sync product_maturity|All 18 probes run the synthetic adapter contract. Only due known failures retry. Ambiguous writes require review and exhausted work stops.|Vendor-specific clearing decisions and monitored sandbox delivery
A09|3|finance groups persistence|Contract dates and overlap are checked. Enrollment and payer decisions respect their effective period.|Payer agreements and contractual pricing logic
A10|2|groups normal_clinical practice_org|Event and download history is scoped by practice. Retention settings and an administrator export are exercised.|Tamper-resistant archival infrastructure, legal holds and DPO review
A11|2|persistence groups|A contained incident blocks booking. Communication publishes a notice and recovery clears it. Invalid transitions are denied.|Monitoring, incident owners and approved notification routes
A12|2|practice_org normal_clinical|The dashboard counts active, canceled and completed visits. Queue filters and saved aggregate snapshots are exercised.|Data quality, reporting definitions and analytics approval
A13|2|normal_clinical persistence|Administrator publishes or withdraws a versioned German notice for two supported test regions. Published copy is visible to the patient.|Regional service authorization and approved public copy
X01|3|normal_workflows decisions|Pharmacy choice, clinician response and patient consent are recorded by distinct actors.|Partner agreement, handoff and settlement
X02|3|clinical normal_workflows|Consent gates ordering. A result must follow an order and review records a disposition.|Lab identity, message mapping, eligibility and escalation
X03|3|groups normal_workflows|Selective enrollment supports denial, effective dates and expiry across roles.|Signed selective contract, claim format and payer acceptance
X04|3|normal_workflows decisions|Regional assignment needs a clinician decision and patient response.|Regional participation agreement, coverage and billing
X05|2|normal_workflows groups|Shift coverage or escalation follows a recorded decision. The app makes no round-the-clock service guarantee.|Verified staffing, measured response times and on-call escalation
X06|3|workflows examples|Written intake produces a request with consent. A clinician reviews it before any synthetic release.|Clinical and intended-use approval before real asynchronous treatment
X07|2|normal_workflows decisions|An assisted assessment ends with a human decision on consultation or in-person assessment.|Approved clinical protocol and intended-purpose assessment
X08|3|provider_sync groups|Typed PVS and HL7 simulators share replay checks. FHIR R4 capability discovery filters supported resources and interactions.|Second contracted PVS with profile, sandbox and end-to-end conformance
"""
levels = {
    "L1": "User interface only",
    "L2": "Local behavior or persisted workflow tested",
    "L3": "Integration boundary implemented with named prerequisites",
    "L4": "Synthetic workflow or provider contract tested with substantive assertions",
    "L5": "Real external exchange verified end to end",
    "L6": "Operational, security and applicable regulatory readiness independently reviewed",
}
scope = {}
for line in (docs/"01-feature-parity.md").read_text().splitlines():
    if re.match(r"^\| [PDAX]\d{2} \|",line):
        key,name,_,dep,criterion=[x.strip() for x in line.strip("|").split("|")]
        assert key not in scope
        scope[key]=(name,dep,criterion)
rows=[]
for line in review.strip().splitlines():
    key,n,checks,evidence,gap=line.split("|")
    name,dep,criterion=scope[key]
    tests=["tests/"+t+".py" for t in checks.split()]
    assert all((root/t).is_file() for t in tests)
    rows.append(dict(id=key,name=name,role=key[0],dependency=dep,acceptance=criterion,
                     achieved_level=int(n),status=evidence,tests=tests,remaining=[gap]))
assert len(rows)==len(scope)==69 and [r["id"] for r in rows]==list(scope)
assert Counter(r["role"] for r in rows)==dict(P=31,D=17,A=13,X=8)
counts=Counter("L"+str(r["achieved_level"]) for r in rows)
assert not set(counts)-set(levels)
data=dict(updated="2026-12-27",framework=levels,capabilities=rows)
(docs/"product-maturity.json").write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n")
out=["# Telepraxis product maturity matrix","",
     "Reviewed 27 December 2026 against the [69 original criteria](01-feature-parity.md). Each level describes the strongest evidenced part of the row. The open work column records the remaining acceptance criteria. No integration is connected and no clinical use is authorized.","",
     "## Evidence levels","","| Level | Count | Interpretation |","|---|---:|---|"]
for level,description in levels.items():
    out.append(f"| {level} | {counts[level]} | {description} |")
out.extend(["","The web app has a tested Chromium PWA shell. There are no native iOS or Android builds in this release. The service worker retains public assets only. Registrations and synthetic practices still expire. All provider exchanges in the suites use fixtures or local simulators.","",
    "See [integration prerequisites](11-external-dependency-register.md), [browser comparisons](14-visual-review.md) and [machine-readable criteria](product-maturity.json). Navigation and route screenshots alone earn no functional level."])
for prefix,label in zip("PDAX",["Patients","Doctors","Administration","Partner workflows"]):
    out.extend(["","## "+label,"","| Capability | Level | Evidence and tests | Open work |","|---|---|---|---|"])
    for row in rows:
        if row["role"]!=prefix:continue
        links=", ".join(f"[{Path(t).stem}](../{t})" for t in row["tests"])
        out.append(f"| {row['id']} · {row['name']} | L{row['achieved_level']} | {row['status']}<br>{links} | {row['remaining'][0]} |")
(docs/"10-product-maturity.md").write_text("\n".join(out)+"\n")
print("Reviewed capabilities",len(rows),dict(counts))
