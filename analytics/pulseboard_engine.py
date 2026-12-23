"""
PulseBoard Core Analytics & AI Verification Engine (Python + SQLite)
--------------------------------------------------------------------
Demonstrates:
  1. SQL Funnel Drop-Off Analysis (Window Functions via SQLite)
  2. Deterministic AI Quote-Grounding Verifier (Hallucination Guardrail)
  3. Auto-Seeded RICE Prioritization Calculator
  4. Two-Proportion Z-Test A/B Experiment Validator (pure stdlib)

Run:
  python analytics/pulseboard_engine.py
"""

import csv
import math
import pathlib
import sqlite3

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"


def load_database() -> sqlite3.Connection:
    conn = sqlite3.connect(":memory:")
    cur = conn.cursor()

    cur.execute(
        """
        CREATE TABLE feedback (
            feedback_id TEXT PRIMARY KEY,
            source TEXT,
            screen_tag TEXT,
            rating INTEGER,
            text TEXT
        )
        """
    )
    cur.execute(
        """
        CREATE TABLE funnel_steps (
            step_order INTEGER PRIMARY KEY,
            screen_name TEXT,
            users_reached INTEGER
        )
        """
    )

    with open(DATA_DIR / "sample_feedback.csv", newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            cur.execute(
                "INSERT INTO feedback VALUES (?, ?, ?, ?, ?)",
                (row["feedback_id"], row["source"], row["screen_tag"], int(row["rating"]), row["text"]),
            )

    with open(DATA_DIR / "sample_funnel_events.csv", newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            cur.execute(
                "INSERT INTO funnel_steps VALUES (?, ?, ?)",
                (int(row["step_order"]), row["screen_name"], int(row["users_reached"])),
            )

    conn.commit()
    return conn


def compute_funnel_dropoffs(conn: sqlite3.Connection):
    query = """
    SELECT
        step_order,
        screen_name,
        users_reached,
        LAG(users_reached) OVER (ORDER BY step_order) AS prev_users,
        CASE
            WHEN LAG(users_reached) OVER (ORDER BY step_order) IS NULL THEN 0
            ELSE LAG(users_reached) OVER (ORDER BY step_order) - users_reached
        END AS users_lost,
        CASE
            WHEN LAG(users_reached) OVER (ORDER BY step_order) IS NULL THEN 0.0
            ELSE ROUND(
                100.0 * (LAG(users_reached) OVER (ORDER BY step_order) - users_reached)
                / LAG(users_reached) OVER (ORDER BY step_order), 1
            )
        END AS drop_off_pct
    FROM funnel_steps
    ORDER BY step_order;
    """
    return conn.execute(query).fetchall()


def verify_ai_claims_against_quotes(conn: sqlite3.Connection):
    """
    Deterministic Quote-Grounding Verifier:
    Checks whether each AI-generated summary claim is backed by verbatim keyword/phrase
    evidence in the real user reviews for that screen. Flags 0-evidence hallucinations.
    """
    ai_candidate_themes = [
        {
            "theme": "Slow Login & OTP Timeouts",
            "screen_tag": "OTP_Screen",
            "evidence_terms": ["otp", "login"],
            "impact": 3.0,
            "confidence": 0.90,
            "effort_pw": 2.5,
        },
        {
            "theme": "Silent Monorepo Import Timeouts (No Progress Bar)",
            "screen_tag": "Repo_Import_Screen",
            "evidence_terms": ["import", "timeout", "hung", "timed out", "indexing"],
            "impact": 2.5,
            "confidence": 0.85,
            "effort_pw": 3.0,
        },
        {
            "theme": "Duplicate UPI Charges & Invoice 500 Errors",
            "screen_tag": "Billing_Screen",
            "evidence_terms": ["charged", "invoice", "500", "upi"],
            "impact": 3.0,
            "confidence": 0.90,
            "effort_pw": 2.0,
        },
        {
            "theme": "Slow Dashboard Chart Loads on Mobile Data",
            "screen_tag": "Dashboard_Screen",
            "evidence_terms": ["dashboard", "charts", "load", "freeze"],
            "impact": 1.5,
            "confidence": 0.80,
            "effort_pw": 2.5,
        },
        {
            "theme": "1-Click Export to Jira & Linear Sprints",
            "screen_tag": "Export_Screen",
            "evidence_terms": ["jira", "linear", "export"],
            "impact": 2.0,
            "confidence": 0.85,
            "effort_pw": 2.0,
        },
        {
            "theme": "[Simulated LLM Hallucination] Users Demand Dark Mode Theme",
            "screen_tag": "Dashboard_Screen",
            "evidence_terms": ["dark mode", "night theme"],
            "impact": 1.0,
            "confidence": 0.50,
            "effort_pw": 1.5,
        },
    ]

    dropoffs = {row[1]: {"users_lost": row[4], "drop_off_pct": row[5]} for row in compute_funnel_dropoffs(conn)}
    results = []

    for item in ai_candidate_themes:
        rows = conn.execute(
            "SELECT feedback_id, text FROM feedback WHERE screen_tag = ?",
            (item["screen_tag"],),
        ).fetchall()

        matched_quotes = [
            (fid, txt)
            for fid, txt in rows
            if any(term in txt.lower() for term in item["evidence_terms"])
        ]

        verified = len(matched_quotes) > 0
        screen_loss = dropoffs.get(item["screen_tag"], {"users_lost": 0, "drop_off_pct": 0.0})
        # Scale reach: real screen drop-off users + weighted complaint volume
        reach = screen_loss["users_lost"] + (len(matched_quotes) * 25)
        rice = round((reach * item["impact"] * item["confidence"]) / item["effort_pw"], 1) if verified else 0.0

        results.append(
            {
                "theme": item["theme"],
                "screen": item["screen_tag"],
                "verified": verified,
                "matched_count": len(matched_quotes),
                "sample_quote": matched_quotes[0][1] if matched_quotes else "NONE — QUARANTINED",
                "drop_off_pct": screen_loss["drop_off_pct"],
                "reach": reach,
                "rice_score": rice,
            }
        )

    results.sort(key=lambda r: (r["verified"], r["rice_score"]), reverse=True)
    return results


def ab_two_proportion_z_test(ctrl_n: int, ctrl_conv: int, var_n: int, var_conv: int):
    """Two-tailed z-test for conversion rate lift with n>=200 sample guardrail."""
    p1 = ctrl_conv / ctrl_n
    p2 = var_conv / var_n
    p_pool = (ctrl_conv + var_conv) / (ctrl_n + var_n)
    se = math.sqrt(p_pool * (1 - p_pool) * (1 / ctrl_n + 1 / var_n))
    z = (p2 - p1) / se if se > 0 else 0.0
    # Two-tailed p-value via complementary error function
    p_val = math.erfc(abs(z) / math.sqrt(2.0))
    rel_lift = ((p2 - p1) / p1) * 100.0 if p1 > 0 else 0.0
    underpowered = ctrl_n < 200 or var_n < 200
    return {
        "ctrl_rate_pct": round(p1 * 100, 2),
        "var_rate_pct": round(p2 * 100, 2),
        "rel_lift_pct": round(rel_lift, 2),
        "z_score": round(z, 3),
        "p_value": round(p_val, 5),
        "decision": "KEEP RUNNING (Underpowered n<200)"
        if underpowered
        else ("SHIP VARIANT (Statistically Significant)" if p_val < 0.05 and p2 > p1 else "NO SIGNIFICANT LIFT"),
    }


if __name__ == "__main__":
    conn = load_database()

    print("\n=== 1. SQL FUNNEL DROP-OFF ANALYSIS ===")
    for step, screen, reached, prev, lost, pct in compute_funnel_dropoffs(conn):
        print(f"Step {step}: {screen:<22} | Reached: {reached:>4} | Lost: {lost:>3} | Drop-off: {pct:>5.1f}%")

    print("\n=== 2. QUOTE-VERIFIED CLUSTERS & RICE RANKING ===")
    for idx, r in enumerate(verify_ai_claims_against_quotes(conn), start=1):
        status = "VERIFIED" if r["verified"] else "QUARANTINED (HALLUCINATION)"
        print(
            f"#{idx} [{status}] {r['theme']}\n"
            f"    Screen: {r['screen']} (Drop-off: {r['drop_off_pct']}%) | Quotes Matched: {r['matched_count']} | RICE: {r['rice_score']}\n"
            f"    Evidence: \"{r['sample_quote']}\""
        )

    print("\n=== 3. POST-SHIP A/B VALIDATION (OTP Redesign Experiment) ===")
    ab = ab_two_proportion_z_test(ctrl_n=680, ctrl_conv=350, var_n=695, var_conv=462)
    for k, v in ab.items():
        print(f"  {k}: {v}")
