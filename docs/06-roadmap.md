# Feasibility, roadmap, effort and costs
Initial planning assumptions, not vendor quotes or binding schedules. Goal is full functional and operational parity, not a reduced-scope MVP. Separate synthetic development, integration verification and commercial launch. All estimates require refinement after vendor discovery and authorized product walkthroughs.

## Direct answers to the eight feasibility questions
1. Own-build: independent branded mobile/web apps, portals, scheduling, queue, intake, identity workflow, support, finance ledger, document release, partner configuration, integration adapters, analytics and administration.
2. External: approved PVS/TI path, certified video, insurance/KV settlement procedure, PSP if collecting payment, identity provider if required, messaging infrastructure, pharmacy/lab/insurer partner channels, compliant hosting. See [02](02-integrations.md).
3. From practice and INDAMED: software edition, licenses, version, IT contact, specs, scopes, authorized connectivity, test environment, actual billing format, DPA, pricing and lead times. See [07](07-indamed-discovery.md).
4. Full MEDICAL OFFICE embedding cannot be promised: public HL7 description is not proof of unrestricted write access, clinical signing or an embeddable doctor UI. Prefer integrated handoffs/status and PVS-authoritative records; validate each operation.
5. Build now: all non-regulated application flows against typed synthetic contracts, including end-to-end simulations of external outcomes; no real patient treatment.
6. Recommended stack: React Native/TypeScript, Next.js, Django/DRF, PostgreSQL, Redis/Celery, WebSockets; modular monolith and adapter boundary. See [03](03-architecture.md).
7. Effort: scenarios below; commercial parity depends on integrations, physician coverage, contracts and evidence, not just development.
8. Costs: budget envelopes below; provider-specific prices/availability unknown until written offers.

## Delivery plan
| Wave | Deliverables | Exit criteria |
|---|---|---|
| W0 Discovery (week 1–2) | Product inventory, architecture, approved clinical boundaries, vendor outreach, practice/KV contact | Evidence and IDs tracked, partner requests sent by owner, decisions logged |
| W1 Foundation (week 1–3) | Monorepo, CI, identity, tenants, role boundaries, design system, synthetic fixtures | Reproducible builds, test isolation and RBAC tests |
| W2 Patient/doctor (week 2–6) | Apps, intake, queue, appointments, doctor workflow, admin | End-to-end synthetic success and failure flows |
| W3 Remaining parity (week 4–10) | Billing, document lifecycle, support, partner programs, specialty and guardian flows, accessibility | Feature matrix synthetic acceptance complete |
| W4 Integrations (start parallel when accessible) | PVS, video, payment, coverage, billing, partner adapter validation | Real approved test environments, reconciled outcomes, no fake success |
| W5 Operational readiness | Security, DPIA, clinical review, legal, business contracts, physician staffing, DR, store review | C01–C22 signed or documented not applicable; scoped live pilot authorized |
| W6 Full launch and expansion | Measured production pilot, supported care scope, partner services, second PVS and capacity | All target parity features verified and approved, operational SLAs demonstrated |

A 2–3 week accelerated AI-assisted synthetic prototype may be feasible with tight coordination, but is not a credible promise of complete, tested clinical/commercial parity. Illustrative planning range for software feature-complete synthetic baseline: 8–12 weeks with an experienced parallel team (4–6 engineers plus QA/product); 24–50 engineering/QA person-weeks plus specialist input, refine after backlog sizing. Integration and compliance often run in parallel and may take additional weeks to months; full operational parity may take 4–12+ months depending on contracts, staffing, clinical product classification, certification and access. These are judgment-based planning assumptions, not verified market lead times. A single developer cannot be assumed to achieve the parallel-team schedule.

## Budget envelopes (EUR, ex VAT, assumptions only)
| Item | One-time | Recurring / variable | Basis |
|---|---:|---:|---|
| PVS interface and onboarding | 2,000–20,000+ | 100–2,000+/month | placeholder, request exact quote per practice/module |
| Certified video integration | 1,000–15,000+ | 200–3,000+/month or per encounter | placeholder, embedded license quote needed |
| Privacy/legal/clinical/regulatory review | 10,000–50,000+ | 1,000–5,000+/month | external specialist budgeting; MDR pathway can materially exceed |
| Security assessment and penetration test | 5,000–25,000+ | periodic reassessment | scope-dependent |
| Hosting, monitoring, recovery | 1,000–5,000 | 500–5,000+/month | initial low/moderate volume; C5/managed security scope can increase |
| Identity / notification | quote | per verification/message | volume and assurance dependent |
| PSP | quote | per transaction | healthcare merchant terms and flow |
| Insurance, pharmacy, lab, KV | unknown | contractual | no public universal price; no guaranteed access |
| App distribution | current store account fees | annual/one-time per platform | confirm region/account |
| Physician network and support | unknown | staffing and clinical operating costs | depends on capacity and contracts |

For illustrative engineering cost only: 24–50 person-weeks × assumed €2,000–4,000/person-week = €48k–200k; replace rate with actual internal cost. External estimates are placeholders, not INDAMED or TeleClinic prices; no reliable total until quotes and workload. Do not confuse cost of software with medical provider compensation, insurance revenue or business launch capital. Track fixed costs, per consultation cost, clinician capacity and contribution margin under low/base/high volume.

## Critical decisions / owners
Sponsor: legal entity/operating model and partner outreach; medical lead: scope, clinical safety and clinician network; integration lead: INDAMED and video proof of access; DPO/security: data architecture, hosting and DPIA; finance: billing and fee model; product/engineering: full parity matrix, implementation and UX. First decision is written INDAMED API/HL7 feasibility, certified video shortlist and responsible KV confirmation in parallel with W0/W1. No need to wait for these to code synthetic functionality. Record dates and blockers; no production enablement without signed evidence.
