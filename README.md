# PulseBoard — AI Customer Feedback Intelligence & RICE Prioritization Platform

> **Product Requirements Document (PRD), Agile Execution Timeline (Jira / Linear / Notion), Figma Wireframe Specs, Python/SQL Analytics Engine, and Interactive Prototype**  
> Built as an end-to-end Product Management portfolio project demonstrating Product Discovery, AI Output Verification, Feature Prioritization, Cross-Functional Delivery, and Product Analytics.

---

## 60-Second Elevator Pitch

Product teams drown in 500+ scattered app store reviews, support tickets, and user feedback logs every month. Reading them manually takes days, while generic LLM summaries hallucinate themes without proof.

**PulseBoard** solves this end-to-end in 4 steps:
1. **Cluster:** Groups raw user complaints into actionable themes (e.g., *"72 users reported slow login / OTP timeouts"*).
2. **Verify (AI Reliability):** Automatically grounds every AI theme summary against **exact verbatim user quotes** with a deterministic citation match score—flagging unverified AI claims before PMs act on them.
3. **Correlate with Drop-Offs:** Joins each complaint theme with product funnel telemetry (SQL) to show **which exact screen users quit on** and the revenue/activation impact.
4. **Prioritize & Ship:** Auto-populates a **RICE Prioritization Calculator** and exports top initiatives directly into **Jira / Linear** sprints and **Notion** roadmaps.

---

## JD Tool & Skill Coverage Map

| Tool / Practical Skill | How It Is Built Into This Project | File Location |
| :--- | :--- | :--- |
| **Product Requirement Document (PRD)** | Complete Notion-ready PRD with problem, personas, competitor teardown, user stories, Gherkin AC, AI guardrails & A/B test plan | [`docs/PRD-PulseBoard.md`](docs/PRD-PulseBoard.md) |
| **Jira (Scrum Sprints & Epics)** | 18-ticket Scrum backlog across 4 two-week sprints with Epics, Story Points & Acceptance Criteria (importable CSV) | [`tools/jira-linear-backlog.csv`](tools/jira-linear-backlog.csv) |
| **Linear (Cycles & Milestones)** | Mapped to Linear Cycles (C1–C4), Priority levels (`Urgent/High/Medium`), and Milestone gates | [`tools/jira-linear-backlog.csv`](tools/jira-linear-backlog.csv) |
| **Notion (Wiki & Roadmap DB)** | Importable Notion Roadmap & Milestone Database CSV + PRD wiki structure | [`tools/notion-roadmap-database.csv`](tools/notion-roadmap-database.csv) |
| **Figma (Wireframes & UI Flows)** | Frame-by-frame wireframe specs, layout grids, interactive clickable prototype & design tokens | [`prototype/pulseboard-wireframes.html`](prototype/pulseboard-wireframes.html) |
| **Python / SQL / Analytics** | Working Python + SQLite analytics engine computing funnel drop-offs, quote-verified clusters, and RICE rankings | [`analytics/pulseboard_engine.py`](analytics/pulseboard_engine.py) |

---

## Quick Start

1. **Read the Full PRD & 8-Week Timeline:** Open [`docs/PRD-PulseBoard.md`](docs/PRD-PulseBoard.md).
2. **Explore the Interactive Prototype & Timeline UI:** Open [`prototype/index.html` / `prototype/pulseboard-wireframes.html`](prototype/pulseboard-wireframes.html) in any browser.
3. **Run the Python + SQL Analytics Engine:**
   ```bash
   python analytics/pulseboard_engine.py
   ```
4. **Import the Timeline into Jira, Linear, or Notion:** Upload [`tools/jira-linear-backlog.csv`](tools/jira-linear-backlog.csv) or [`tools/notion-roadmap-database.csv`](tools/notion-roadmap-database.csv) directly via their built-in CSV importers.
