# Product Requirements Document (PRD): PulseBoard v1.0
### Citation-Grounded Feedback Intelligence, Funnel Drop-Off Correlation & RICE Prioritization

| Notion Metadata | Value |
| :--- | :--- |
| **Status** | `Ready for Engineering Kickoff` |
| **Owner** | Product Manager Intern |
| **Target Launch** | 8 Weeks (4 × 2-Week Agile Sprints / Linear Cycles C1–C4) |
| **Stakeholders** | Product, Engineering (Backend/AI + Frontend), Design (Figma), QA, Data/Analytics |
| **Tracking Tools** | **Notion** (PRD & Decision Log) • **Figma** (Wireframes) • **Linear / Jira** (Sprint Execution & Timeline) |
| **Interactive Spec** | [`prototype/pulseboard-wireframes.html`](../prototype/pulseboard-wireframes.html) |

---

## 1. Executive Summary & Problem Statement

### The Problem
Growth and product teams at fast-moving software companies receive hundreds of unstructured user complaints weekly across App Store reviews, Intercom/Zendesk support tickets, GitHub issues, and in-app feedback forms. Today, PMs face three painful failure modes:
1. **Manual Triage Bottleneck:** Reading 500+ raw messages takes 6–10 hours/week, causing PMs to rely on the "loudest customer" or gut feel instead of real volume.
2. **Unverified AI Summaries (Hallucination Risk):** Dumping reviews into a generic LLM produces plausible-sounding summaries that frequently invent root causes, miscount complaint volume, or drop edge-case severity.
3. **Disconnected Prioritization:** Even when complaints are grouped, PMs cannot easily see **which product screen users actually quit on** (activation/retention impact) or translate insights cleanly into **RICE-ranked Jira/Linear sprint tickets**.

### Product Vision & Hypothesis
> **If** PulseBoard ingests multi-channel user feedback, clusters complaints into themes with **deterministic verbatim quote verification**, overlays **SQL funnel drop-off rates by screen**, and feeds a **live RICE prioritization engine with 1-click Jira/Linear export**,  
> **Then** PMs will cut weekly feedback triage time by **>= 70%** (from ~8 hrs to <2 hrs), achieve **>= 95% citation-verified AI insight accuracy**, and increase **data-backed sprint roadmap adoption to >= 80%**.

---

## 2. Target Personas & Jobs-to-be-Done (JTBD)

### Primary Persona: "Ananya" — Product Manager (B2C / SaaS / DevTools)
* **Daily Workflow:** Triages user feedback in Notion/Zendesk, checks funnel dashboards, writes PRDs, prioritizes Jira/Linear backlogs with engineering.
* **JTBD:** *"When 500+ user reviews and bug reports arrive after a release, I want to immediately see the top verified user pain points linked to real quotes and exact screen drop-offs, so I can confidently justify what engineering builds next."*

### Secondary Persona: "Kabir" — Engineering Lead / Tech Lead
* **Daily Workflow:** Plans 2-week sprints in Jira/Linear; hates vague tickets without user evidence or clear acceptance criteria.
* **JTBD:** *"When Product asks my team to prioritize a fix, I want to see the exact user quotes, affected screen/API flow, and measured drop-off impact right inside the Linear/Jira issue so I can scope effort accurately."*

---

## 3. Competitor Analysis

| Capability | **PulseBoard (Proposed)** | **Productboard** | **Dovetail** | **Canny** | **Enterpret** |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Target Audience** | Startup/Mid-Market PMs & Eng | Enterprise PMs | UX Researchers | SaaS Feedback Portals | Mid-Market/Enterprise |
| **Auto-Clustering of Complaints** | Yes (AI + Deterministic Rules) | Partial (manual tagging heavy) | Yes (research transcripts) | Basic voting board | Yes (strong taxonomy) |
| **AI Quote Verification Guardrail** | **Core Differentiator** (verbatim span check + confidence badge) | None native | Highlight-based (manual) | None | Partial (taxonomy tags) |
| **Screen Funnel Drop-Off Correlation** | **Native SQL Funnel Overlay** (links complaint -> quit screen) | None (requires external BI) | None | None | Limited |
| **Built-in RICE Calculator -> Jira/Linear** | **Native 1-Click Sync** (auto-fills Reach from complaint + drop-off volume) | Paid Enterprise add-on | No | Basic prioritization | No |
| **Setup & Onboarding Time** | **< 10 minutes** (CSV / Webhook) | Weeks (heavy taxonomy setup) | Hours | Minutes | Weeks (custom ontology) |

---

## 4. User Journey Mapping (Current vs. Proposed)

```mermaid
flowchart LR
    subgraph CURRENT["Current Workflow (~8 hrs/week, High Guesswork)"]
        C1["500 Raw Reviews<br/>& Support Tickets"] --> C2["Manual Spreadsheet<br/>or Unverified LLM Prompt"]
        C2 --> C3["Separate BI Tool<br/>to Guess Drop-Offs"]
        C3 --> C4["Subjective Roadmap<br/>Debate in Meeting"]
        C4 --> C5["Manually Copy Tickets<br/>into Jira / Linear"]
    end

    subgraph PROPOSED["PulseBoard Workflow (<45 mins/week, Evidence-Backed)"]
        P1["CSV / Webhook<br/>Feedback + Funnel Logs"] --> P2["AI Theme Clustering<br/>+ Verbatim Quote Verifier"]
        P2 --> P3["Auto-Linked Quit Screen<br/>Drop-Off % (SQL)"]
        P3 --> P4["Auto-Seeded RICE<br/>Prioritization Matrix"]
        P4 --> P5["1-Click Push to<br/>Jira / Linear / Notion"]
    end

    style C2 fill:#451a1a,stroke:#ef4444,color:#fff
    style P2 fill:#1e3a5f,stroke:#3b82f6,color:#fff
    style P5 fill:#14532d,stroke:#22c55e,color:#fff
```

---

## 5. Functional Requirements & Scope

### In-Scope (MVP v1.0)
| Req ID | Priority | Module | Functional Specification |
| :--- | :---: | :--- | :--- |
| **FR-01** | **P0** | Feedback Ingestion | Upload CSV or connect webhook (`id`, `source`, `timestamp`, `screen_tag`, `rating`, `text`) with schema validation, deduplication, and PII redaction (emails/phone numbers). |
| **FR-02** | **P0** | AI Theme Clustering | Group complaints into distinct themes with frequency counts, severity score (`Critical / High / Medium / Low`), and trend delta vs. previous period. |
| **FR-03** | **P0** | **Quote-Grounded AI Verifier** | For every AI-generated theme summary, attach at least **3 exact verbatim source quotes** (`feedback_id` + character offset). Run a deterministic substring/entailment verifier that flags any claim lacking >=85% quote support as **`UNVERIFIED — REVIEW REQUIRED`**. |
| **FR-04** | **P0** | Drop-Off Screen Correlation | Join complaint `screen_tag` against user funnel event logs (`app_install -> signup -> otp_verify -> onboarding -> core_action`) via SQL to display exact step conversion & drop-off % alongside each complaint cluster. |
| **FR-05** | **P0** | Live RICE Prioritization Engine | Auto-populate `Reach` using verified affected users (complaints + screen drop-offs), let PM tune `Impact`, `Confidence`, and `Effort (PW)`, and dynamically rank the backlog. |
| **FR-06** | **P1** | Jira / Linear / Notion Export | Export any prioritized theme as a pre-formatted **Jira/Linear CSV or JSON ticket** containing title, RICE score, top 3 verified user quotes, quit-screen drop-off %, and Gherkin acceptance criteria. |
| **FR-07** | **P1** | Simple A/B Impact Estimator | Built-in two-proportion z-test calculator so PMs can validate post-ship whether fixing the top drop-off screen achieved statistical significance (`p < 0.05`). |

### Explicit Non-Goals (Out of Scope for MVP)
* Real-time audio/video call transcription (Dovetail territory; v2 consideration).
* Automated customer support ticket replies (PulseBoard is a PM discovery & planning tool, not a helpdesk bot).
* Custom enterprise SSO/RBAC (planned for Q3 after core PM retention is proven).

---

## 6. INVEST User Stories & Gherkin Acceptance Criteria

### Story US-01: Upload & Cluster Raw Feedback with Quote Verification
> **As a** Product Manager,  
> **I want** PulseBoard to group 500+ raw customer complaints into themes backed by verified verbatim quotes,  
> **So that** I can trust AI summaries without manually reading every review.

* **Scenario 1.1 — Verified Theme Generation**
  * **Given** a valid CSV of 500 user reviews containing 72 complaints about OTP/login timeouts
  * **When** the PM runs "Cluster & Verify"
  * **Then** PulseBoard creates the theme *"Slow Login & OTP Timeouts"* showing `72 mentions`, links at least 3 exact verbatim quotes with source IDs, and displays a green `VERIFIED (97% Quote Grounded)` badge.
* **Scenario 1.2 — Hallucination Catch & Quarantine**
  * **Given** an LLM summary generates a claim (*"Users request dark mode"*) supported by 0 matching quotes in the cluster
  * **When** the deterministic Quote Verifier executes
  * **Then** the claim is flagged amber `UNVERIFIED — 0 MATCHING QUOTES`, visually struck/muted from the executive summary, and prevented from auto-exporting to Jira/Linear until manually edited or dismissed.

### Story US-02: Correlate Complaint Themes with Exact Drop-Off Screens
> **As a** Growth/Product Manager,  
> **I want** to see which funnel step users abandon alongside each complaint cluster,  
> **So that** I prioritize fixes that move Activation and Retention instead of noisy low-impact requests.

* **Scenario 2.1 — Funnel Drop-Off Overlay**
  * **Given** funnel event logs showing 1,000 installs -> 600 signups -> 310 OTP verified (48.3% drop-off at `OTP_Screen`) -> 150 core action completed
  * **When** the PM inspects the *"Slow Login & OTP Timeouts"* cluster tagged `OTP_Screen`
  * **Then** PulseBoard displays a red `48.3% Screen Drop-Off (290 users lost)` pill next to the cluster and surfaces it as the #1 Activation bottleneck.

### Story US-03: Prioritize with RICE & Export to Jira / Linear
> **As a** Product Manager preparing Sprint Planning,  
> **I want** to adjust RICE scores interactively and export the top-ranked item to Jira/Linear,  
> **So that** Engineering receives a complete, evidence-backed ticket in under 60 seconds.

* **Scenario 3.1 — Live Ranking & Ticket Export**
  * **Given** 6 verified complaint clusters in the RICE table
  * **When** the PM adjusts Effort from `4.0 PW` to `2.0 PW` on *"OTP Retry & Fallback Auth"* and clicks **"Export to Jira / Linear"**
  * **Then** the RICE score recalculates immediately, updates rank position, and downloads a valid Jira/Linear ticket payload pre-filled with the RICE score, 3 verbatim quotes, and screen drop-off metrics.

---

## 7. Figma Wireframe Blueprint & Design Specifications

*(Interactive clickable version implemented in [`prototype/pulseboard-wireframes.html`](../prototype/pulseboard-wireframes.html))*

| Figma Frame | Primary Layout Structure | Key Interactive Components | Edge / Empty States Designed |
| :--- | :--- | :--- | :--- |
| **Frame 1: Ingestion & Cluster Inbox** | 2-Column Split: Left = Theme List sorted by Impact; Right = Evidence Drawer | Severity pill, `VERIFIED / UNVERIFIED` AI citation badge, clickable verbatim quote cards with character highlights | Empty CSV upload prompt; Partial schema warning toast; Quarantined hallucination warning banner |
| **Frame 2: Quit-Screen Funnel & RICE Ranker** | Top = Horizontal 5-Step Conversion Funnel Bar; Bottom = Interactive RICE Table + Tuning Sliders | Step-to-step conversion % badges, highlighted worst drop-off screen, live Reach/Impact/Confidence/Effort sliders | Missing funnel log fallback (hides funnel overlay cleanly without breaking RICE) |
| **Frame 3: Agile Timeline (Jira / Linear / Notion)** | 4-Sprint / 4-Cycle Horizontal Milestone Board + Dependency Flow | Filter by Tool View (`Jira Scrum` / `Linear Cycles` / `Notion Roadmap`), Story Point totals, Owner tags | Over-capacity sprint warning (>20 SP per sprint) |
| **Frame 4: Post-Ship A/B Validation Modal** | Two-column Control vs. Variant input + Z-Test Result Banner | Visitors & Conversions inputs, live Lift %, p-value, `SHIP / KEEP RUNNING` decision badge | Under-powered sample size warning (`n < 200 per variant`) |

---

## 8. Agile Execution Timeline & Gantt Chart (8-Week MVP Plan — Jira, Linear & Notion)

### Visual Gantt Chart (Mermaid — Renders Natively in GitHub & Notion)

```mermaid
gantt
    title PulseBoard v1.0 — 8-Week Agile Execution Gantt Chart (Jan–Feb 2027)
    dateFormat  YYYY-MM-DD
    axisFormat  %b %d

    section Sprint 1 / Linear Cycle 1 (Foundation)
    PB-101 CSV & Webhook Ingestion API          :done, pb101, 2027-01-04, 5d
    PB-102 Local PII Scrubber (Email/Phone)     :done, pb102, 2027-01-06, 7d
    PB-103 SQLite/Postgres Funnel Schema        :done, pb103, 2027-01-05, 9d
    PB-104 Figma 4-Frame Wireframes & Tokens    :done, pb104, 2027-01-04, 12d
    M1 Gate - Data & Design Sign-Off            :milestone, m1, 2027-01-15, 0d

    section Sprint 2 / Linear Cycle 2 (AI Core)
    PB-201 Semantic Complaint Clustering        :active, pb201, 2027-01-18, 10d
    PB-202 Deterministic Quote Verifier (>=95%) :active, pb202, 2027-01-20, 10d
    PB-203 Cluster Inbox & Quarantine UI        :active, pb203, 2027-01-25, 5d
    M2 Gate - AI Eval Precision >=95%           :milestone, m2, 2027-01-29, 0d

    section Sprint 3 / Linear Cycle 3 (Funnel & RICE)
    PB-301 SQL Screen Drop-Off Funnel Engine    :pb301, 2027-02-01, 5d
    PB-302 Live RICE Matrix & Sliders           :pb302, 2027-02-03, 10d
    PB-303 A/B Z-Test Calculator (n>=200)       :pb303, 2027-02-08, 5d
    M3 Gate - End-to-End Analytics Ready        :milestone, m3, 2027-02-12, 0d

    section Sprint 4 / Linear Cycle 4 (Launch & QA)
    PB-401 Jira / Linear / Notion Export        :pb401, 2027-02-15, 5d
    PB-402 Telemetry & 25-Case QA Eval Suite    :pb402, 2027-02-17, 8d
    PB-403 20-PM Closed Beta & Readout          :pb403, 2027-02-22, 5d
    M4 Gate - Beta Launch Go-Live               :milestone, m4, 2027-02-26, 0d
```

### Release Pipeline Overview

```mermaid
flowchart LR
    S1["Sprint 1 / Linear Cycle 1<br/>Weeks 1–2: Foundation<br/>• CSV Ingestion & PII Scrub<br/>• SQLite/Postgres Schema<br/>• Figma Design System"] --> S2["Sprint 2 / Linear Cycle 2<br/>Weeks 3–4: AI Core<br/>• Feedback Clustering Engine<br/>• Verbatim Quote Verifier<br/>• Hallucination Quarantine UX"]
    S2 --> S3["Sprint 3 / Linear Cycle 3<br/>Weeks 5–6: Growth & Prioritization<br/>• SQL Funnel Drop-Off Engine<br/>• Live RICE Calculator<br/>• A/B Z-Test Validator"]
    S3 --> S4["Sprint 4 / Linear Cycle 4<br/>Weeks 7–8: Integrations & Launch<br/>• Jira / Linear / Notion Export<br/>• QA & AI Eval Benchmark<br/>• Closed Beta & Telemetry"]

    style S1 fill:#1e293b,stroke:#64748b,color:#fff
    style S2 fill:#1e3a5f,stroke:#3b82f6,color:#fff
    style S3 fill:#3b1f5e,stroke:#8b5cf6,color:#fff
    style S4 fill:#14532d,stroke:#22c55e,color:#fff
```

### Detailed Multi-Tool Timeline Schedule
*(Full importable backlog in [`tools/jira-linear-backlog.csv`](../tools/jira-linear-backlog.csv) and [`tools/notion-roadmap-database.csv`](../tools/notion-roadmap-database.csv))*

| Timeline | Jira Sprint | Linear Cycle | Notion Milestone | Key Deliverables | Owner(s) | Story Pts | Exit Gate / Definition of Done |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: | :--- |
| **Weeks 1–2** | Sprint 1 | Cycle 1 (`Foundation`) | `M1: Data & Design Ready` | `PB-101` CSV/Webhook ingest + PII scrubber; `PB-102` SQL funnel & feedback schema; `PB-103` Figma wireframe kit & design review | Backend, Data, Design, PM | 18 SP | 500-row CSV uploads in <3s with 0 PII leaks; Figma frames signed off |
| **Weeks 3–4** | Sprint 2 | Cycle 2 (`AI Core`) | `M2: Verified AI Clustering` | `PB-201` Semantic theme clustering; `PB-202` Deterministic verbatim quote verifier; `PB-203` Cluster Inbox + Quarantine UI | AI/ML Eng, Frontend, PM | 21 SP | AI quote verification achieves **>=95% precision** on 100-review golden eval set |
| **Weeks 5–6** | Sprint 3 | Cycle 3 (`Analytics & RICE`) | `M3: Prioritization Engine` | `PB-301` SQL screen drop-off funnel engine; `PB-302` Live RICE calculator synced with drop-off Reach; `PB-303` A/B z-test calculator | Data/SQL, Frontend, PM | 19 SP | Funnel drop-offs reconcile 100% with raw SQL; RICE re-ranks <50ms |
| **Weeks 7–8** | Sprint 4 | Cycle 4 (`Launch & QA`) | `M4: Beta Launch` | `PB-401` 1-Click Jira/Linear/Notion CSV & JSON export; `PB-402` Privacy telemetry & QA regression suite; `PB-403` Pilot launch (20 PMs) | Full Stack, QA, PM | 16 SP | 0 P0 bugs; >=70% of beta PMs export >=1 prioritized ticket in Week 1 |

---

## 9. AI Reliability, Edge Cases & Product Metrics

### AI Reliability Guardrails
1. **Zero Uncited Claims:** Every summary sentence must map to >=1 verified `feedback_id`; unsupported claims are auto-quarantined.
2. **Sarcasm & Mixed-Sentiment Reviews:** Reviews like *"Great app if you love waiting 5 minutes for an OTP!"* are classified via sentiment + aspect extraction rather than keyword matching alone; borderline items (`confidence < 0.70`) go to a *"Needs Quick Review"* bucket.
3. **Small-Sample Guardrail:** A/B calculator refuses to display "Statistically Significant" if sample size per variant `< 200`, preventing PMs from shipping based on statistical noise.

### Success Metrics & AARRR Instrumentation

| Metric Type | Metric Name | Baseline | 90-Day Target | How Measured (SQL / Analytics) |
| :--- | :--- | :---: | :---: | :--- |
| **North Star** | **Evidence-Backed Tickets Shipped / Active PM / Month** | 0 | **>= 4.0** | `ticket_exported` linked to verified cluster |
| **Activation** | First Verified Cluster + Drop-Off Report within 15 mins of signup | N/A | **>= 65%** | Funnel SQL from `workspace_created` -> `cluster_verified` |
| **Engagement** | Weekly Triage Time Saved per PM | ~8 hrs/wk | **<= 2 hrs/wk (-75%)** | In-app session duration + post-beta PM survey |
| **Retention** | W4 Retained PM Teams | N/A | **>= 45%** | Weekly cohort SQL on `rice_updated` or `ticket_exported` |
| **AI Guardrail 1** | **Quote-Verification Precision** (audited weekly sample) | N/A | **>= 95%** | Human audit of 50 random verified quotes/week |
| **AI Guardrail 2** | Hallucination Quarantine Rate | N/A | **<= 6%** | `claims_quarantined / total_claims_generated` |
| **Perf Guardrail** | 500-Review Clustering + Verification Latency (P95) | N/A | **<= 8.0 sec** | Backend span telemetry |

### Core SQL Query Spec (Funnel Drop-Off by Screen)
```sql
WITH step_counts AS (
  SELECT
    step_order,
    screen_name,
    COUNT(DISTINCT user_id) AS users_reached
  FROM funnel_events
  GROUP BY step_order, screen_name
)
SELECT
  step_order,
  screen_name,
  users_reached,
  LAG(users_reached) OVER (ORDER BY step_order) AS prev_step_users,
  ROUND(
    100.0 * (LAG(users_reached) OVER (ORDER BY step_order) - users_reached)
    / NULLIF(LAG(users_reached) OVER (ORDER BY step_order), 0),
    1
  ) AS drop_off_pct
FROM step_counts
ORDER BY step_order;
```


---

## 10. Executive Governance: RACI Matrix, Risk Register & Security Architecture

### Stakeholder RACI Matrix

| Workstream | Product Manager | Tech Lead / Backend | AI / ML Eng | Product Designer (Figma) | QA Lead |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **PRD, Prioritization & Roadmap** | **A / R** | C | C | C | I |
| **Figma Wireframes & UX Flows** | **A** | C | I | **R** | I |
| **Ingestion API, PII Scrub & SQL Funnel** | C | **A / R** | I | I | C |
| **AI Clustering & Quote Grounding Verifier** | **A** | C | **R** | I | C |
| **Jira / Linear / Notion Export & QA Sign-Off** | **A** | **R** | C | I | **R** |

*(R = Responsible, A = Accountable, C = Consulted, I = Informed)*

### Risk & Mitigation Register

| Risk ID | Risk Description | Likelihood | Impact | Mitigation & Contingency Plan |
| :--- | :--- | :---: | :---: | :--- |
| **R-01** | **LLM Hallucinates Complaint Themes** | High | Critical | Enforce deterministic substring/entailment verifier (`PB-202`); quarantine 0-quote claims; audit 50 random citations/week (SLA >=95%). |
| **R-02** | **PII Leakage in Uploaded Support Tickets** | Medium | Critical | Run regex + NER scrubbing locally before any text reaches embedding/LLM APIs (`PB-102`); block raw email/phone storage via unit tests. |
| **R-03** | **Funnel Log Schema Mismatch Across Teams** | Medium | High | Provide guided column mapper on CSV import + graceful degradation (RICE calculator stays usable even if funnel logs are absent). |
| **R-04** | **Clustering Latency Spikes (>8s P95) on 1,000+ Reviews** | Medium | Medium | Show instant deterministic screen-tag counts in <1s while streaming semantic sub-clusters asynchronously in batches. |
| **R-05** | **Scope Creep into Live 2-Way Jira/Linear OAuth Sync** | High | Medium | Explicitly gate v1.0 to zero-auth CSV/JSON/Markdown export (`PB-401`); defer OAuth sync to v1.1 after Beta W4 retention >=45%. |

### Data Privacy & Security Invariants
* **Zero PII Retention:** Customer emails, phone numbers, and auth tokens are masked (`[REDACTED_EMAIL]`, `[REDACTED_PHONE]`) prior to indexing or AI clustering.
* **Tenant Isolation:** Workspace feedback tables and funnel event logs are strictly partitioned by `workspace_id`.
* **Auditable AI Lineage:** Every cluster insight stores immutable `feedback_id` pointers so stakeholders can audit every claim back to the original raw user review in 1 click.
