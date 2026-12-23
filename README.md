# PulseBoard — AI Customer Feedback Intelligence & RICE Prioritization Platform

> **End-to-End Product Management Portfolio:** Live Notion Executive PRD • Live Notion & Linear 8-Week Gantt Timelines • Interactive Prototype (GitHub Pages) • Jira/Linear/Notion Importable Backlogs • Runnable Python + SQL Analytics Engine

---

## Live Portfolio Links (Click to Explore)

| Artifact / Tool | Live URL |
| :--- | :--- |
| **Interactive Prototype & Wireframes (GitHub Pages)** | https://shivali-10.github.io/pulseboard-pm-project/prototype/ |
| **Figma Wireframes & Design System (Public View)** | https://www.figma.com/design/ab403LspmrwlBpxl62dqrw/PulseBoard-v1.0-%E2%80%94-Wireframes---User-Flow?node-id=0-1&p=f&t=rSnznJZ1UeLupRxO-0 |
| **Executive PRD (Published in Notion)** | https://bead-tithonia-9d2.notion.site/PulseBoard-v1-0-Product-Requirements-Document-PRD-71fdc1627a3f83c6b936815101305f52 |
| **8-Week Agile Gantt Timeline & Roadmap (Published in Notion)** | https://bead-tithonia-9d2.notion.site/43fdc1627a3f80c3a3cef1ab4bd6b5d7 |
| **Linear Project, 4 Milestones & 13 Sprint Issues** | https://linear.app/pulseboard-shivali/project/pulseboard-v10-ai-feedback-and-rice-platform-6eb8542dd498/overview |
| **Jira Scrum Board & 8-Week Timeline (4 Epics + 13 Stories)** | https://shivaliv691.atlassian.net/jira/software/projects/PB/boards/2/timeline |
| **Markdown PRD + Mermaid Gantt Chart (GitHub)** | [`docs/PRD-PulseBoard.md`](docs/PRD-PulseBoard.md) |

---

## 60-Second Executive Summary

Product teams drown in 500+ scattered app store reviews, support tickets, and user feedback logs every month. Reading them manually takes ~8 hours/week, while generic LLM summaries hallucinate themes without proof.

**PulseBoard** solves this end-to-end in 4 steps:
1. **Cluster:** Groups raw user complaints into actionable themes (e.g., *"72 users reported slow login / OTP timeouts"*).
2. **Verify (AI Reliability):** Grounds every AI theme summary against **exact verbatim user quotes** via a deterministic citation verifier—quarantining 0-evidence LLM hallucinations before PMs act on them.
3. **Correlate with Drop-Offs (SQL):** Joins complaint themes with funnel event logs using SQL `LAG()` window functions to show **which exact screen users quit on** (highlighting `OTP_Screen` at **48.5% drop-off**).
4. **Prioritize & Ship:** Auto-populates a **RICE Prioritization Calculator**, exports evidence-backed tickets to **Jira / Linear / Notion**, and validates post-ship lift with a **Two-Proportion Z-Test A/B Calculator** (`n >= 200` guardrail).

---

## Live Tool Visualizations (Figma, Jira, Linear & Notion)

### Figma — 4-Screen Wireframes, User Flow & Design Tokens
![Figma 4-Screen Wireframes](assets/figma-wireframes.png)

### Jira — 8-Week Scrum Epic Timeline (`PB-1` to `PB-4`, 17 Issues)
![Jira 8-Week Scrum Gantt Timeline](assets/jira-gantt-timeline.png)

### Linear — 8-Week Project Timeline & Milestones (`M1–M4`)
![Linear 8-Week Roadmap Timeline](assets/linear-roadmap-timeline.png)

### Notion — 8-Week Agile Gantt Timeline Database (`Jan–Feb 2027`)
![Notion 8-Week Gantt Timeline](assets/notion-gantt-timeline.png)

---

## JD Tool & Practical Skill Coverage

| Practical Skill / Tool | Artifact in This Repository | File / Link |
| :--- | :--- | :--- |
| **Product Requirement Document (PRD)** | Executive PRD: Personas, JTBD, Competitor Teardown, Mermaid User Journeys & Gantt, INVEST User Stories + Gherkin AC, AI Guardrails, RACI, Risk Register & A/B Plan | [`docs/PRD-PulseBoard.md`](docs/PRD-PulseBoard.md) / [Notion](https://bead-tithonia-9d2.notion.site/PulseBoard-v1-0-Product-Requirements-Document-PRD-71fdc1627a3f83c6b936815101305f52) |
| **Notion (Wiki & Gantt Database)** | Live published PRD + 13-task 8-week Timeline (Gantt) database (`Start Date` / `End Date`) | [`tools/notion-roadmap-database.csv`](tools/notion-roadmap-database.csv) / [Notion Gantt](https://bead-tithonia-9d2.notion.site/43fdc1627a3f80c3a3cef1ab4bd6b5d7) |
| **Linear (Milestones, Issues & Timeline)** | Live `PulseBoard` workspace with 4 Milestones (`M1–M4`), 13 prioritized issues (`PUL-2`–`PUL-14`), and Timeline view | [Linear Project](https://linear.app/pulseboard-shivali/project/pulseboard-v10-ai-feedback-and-rice-platform-6eb8542dd498/overview) |
| **Jira (Scrum Epics & Sprints)** | 13-ticket Scrum backlog across 4 two-week sprints (74 Story Points) with ISO dates ready for Jira Timeline (Gantt) import | [`tools/jira-linear-backlog.csv`](tools/jira-linear-backlog.csv) |
| **Figma / Interactive Prototyping** | 4-frame wireframe architecture, design tokens & live 4-tab clickable web prototype | [`prototype/index.html`](prototype/index.html) / [Live Demo](https://shivali-10.github.io/pulseboard-pm-project/prototype/) |
| **Python / SQL / Product Analytics** | Runnable Python + SQLite engine computing SQL `LAG()` drop-offs, deterministic quote-grounding verification, RICE ranking & A/B Z-test | [`analytics/pulseboard_engine.py`](analytics/pulseboard_engine.py) |

---

## Run the Python + SQL Analytics Engine Locally

```bash
python analytics/pulseboard_engine.py
```

Outputs:
1. **SQL Funnel Drop-Off Analysis** across 6 onboarding steps (`OTP_Screen` flagged at 48.5% drop-off / 330 users lost).
2. **Quote-Verified Clusters & RICE Ranking** (automatically quarantines a simulated 0-quote LLM hallucination).
3. **Two-Proportion Z-Test A/B Validation** confirming statistically significant activation lift (`+29.15%`, `z = 5.657`, `p < 0.0001`).
