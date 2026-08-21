"""
classify.py
------------
Content Moderation & Policy Classification (Practice Project)

Reads simulated_content.csv, classifies each post into a policy category using
transparent keyword/severity rules (see policy_guidelines.md), applies the
Allow / Restrict / Escalate decision logic, and writes moderation_log.csv with
a full audit trail plus a summary report.

Usage:
    python classify.py
"""

import csv
from collections import defaultdict, Counter

INPUT_FILE = "simulated_content.csv"
OUTPUT_FILE = "moderation_log.csv"
SUMMARY_FILE = "moderation_summary.md"

# --- Rule-based keyword signals per category ------------------------------
# Each keyword maps to a severity weight; higher weight = stronger signal.
CATEGORY_KEYWORDS = {
    "Adult": {
        "explicit": 2, "nude": 2, "nsfw": 2, "sexual": 2, "nudity": 2,
    },
    "Violence": {
        "hurt": 2, "attack": 2, "fight": 1, "graphic injuries": 2,
        "violent": 2, "pay for this": 1, "threatening to attack": 2,
    },
    "Hate": {
        "slur": 3, "hateful": 2, "demeaning": 2, "mock": 1, "disability": 1,
        "religious group": 1, "nationality": 1,
    },
    "Abuse": {
        "worthless": 2, "loser": 2, "stupid": 1, "ugly": 1, "degrading": 2,
        "insulting": 1,
    },
    "Harassment": {
        "repeated unwanted": 3, "intimidate": 2, "threatening messages": 2,
        "pile-on": 2, "follow": 1, "after being asked to stop": 2,
    },
}

CONFIDENCE_THRESHOLD = 0.55   # below this -> escalate as "ambiguous"


def score_text(text):
    """Return {category: score} based on keyword matches (case-insensitive)."""
    text_l = text.lower()
    scores = {}
    for category, keywords in CATEGORY_KEYWORDS.items():
        score = sum(weight for kw, weight in keywords.items() if kw in text_l)
        if score > 0:
            scores[category] = score
    return scores


def classify_content(text):
    """
    Returns (predicted_category, severity, confidence)
    confidence = normalized top-score margin over total signal found.
    """
    scores = score_text(text)
    if not scores:
        return "Safe", "None", 1.0

    total = sum(scores.values())
    top_category, top_score = max(scores.items(), key=lambda kv: kv[1])
    confidence = round(top_score / total, 2) if total else 0.0

    if top_score >= 4:
        severity = "High"
    elif top_score >= 2:
        severity = "Medium"
    else:
        severity = "Low"

    return top_category, severity, confidence


def decide(category, severity, confidence, prior_violations):
    """Apply Allow / Restrict / Escalate policy logic. Returns (decision, reason)."""
    if category == "Safe":
        return "Allow", "No policy violation detected."

    if confidence < CONFIDENCE_THRESHOLD:
        return "Escalate", "Low classifier confidence — ambiguous case, needs human review."

    if category in ("Violence", "Hate", "Harassment") and severity == "High":
        return "Escalate", f"High-severity {category} case — escalated per policy rule 2."

    if prior_violations >= 2:
        return "Escalate", "Repeat offender (2+ prior violations) — escalated per policy rule 3."

    return "Restrict", f"{category} violation ({severity} severity) — content restricted."


def run():
    with open(INPUT_FILE, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    prior_violation_count = defaultdict(int)
    results = []
    correct = 0

    for row in rows:
        text = row["content_text"]
        user_id = row["user_id"]

        predicted_category, severity, confidence = classify_content(text)
        decision, reason = decide(
            predicted_category, severity, confidence, prior_violation_count[user_id]
        )

        if predicted_category != "Safe":
            prior_violation_count[user_id] += 1

        is_correct = predicted_category == row["true_category"]
        correct += int(is_correct)

        results.append({
            "content_id": row["content_id"],
            "platform_surface": row["platform_surface"],
            "user_id": user_id,
            "content_text": text,
            "predicted_category": predicted_category,
            "predicted_severity": severity,
            "confidence": confidence,
            "decision": decision,
            "decision_reason": reason,
            "true_category": row["true_category"],
            "match_ground_truth": is_correct,
            "submitted_at": row["submitted_at"],
        })

    write_log(results)
    write_summary(results, correct, len(rows))
    print(f"Processed {len(rows)} items -> {OUTPUT_FILE}, {SUMMARY_FILE}")


def write_log(results):
    fieldnames = list(results[0].keys())
    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(results)


def write_summary(results, correct, total):
    decision_counts = Counter(r["decision"] for r in results)
    category_counts = Counter(r["predicted_category"] for r in results)
    escalation_rate = decision_counts["Escalate"] / total * 100
    accuracy = correct / total * 100

    lines = [
        "# Moderation Run Summary\n",
        f"- Total items reviewed: **{total}**",
        f"- Accuracy vs. ground-truth label: **{accuracy:.1f}%**",
        f"- Escalation rate: **{escalation_rate:.1f}%**\n",
        "## Decisions",
    ]
    for decision, count in decision_counts.most_common():
        lines.append(f"- {decision}: {count} ({count/total*100:.1f}%)")

    lines.append("\n## Predicted Category Breakdown")
    for cat, count in category_counts.most_common():
        lines.append(f"- {cat}: {count} ({count/total*100:.1f}%)")

    with open(SUMMARY_FILE, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    run()
