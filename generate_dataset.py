"""
generate_dataset.py
--------------------
Creates a simulated dataset of user-generated content (UGC) posts for the
Content Moderation & Policy Classification practice project.

This is SYNTHETIC data only — no real user content, no real platform data.
Output: simulated_content.csv
"""

import csv
import random
from datetime import datetime, timedelta

random.seed(42)

# --- Synthetic content bank, grouped by the category it's meant to represent ---
CONTENT_BANK = {
    "Safe": [
        "Just finished my morning run, feeling great!",
        "Excited to share my new recipe for banana bread.",
        "Can anyone recommend a good book for the weekend?",
        "Beautiful sunset at the beach today.",
        "My team just shipped a new feature, so proud of everyone.",
        "Looking for study tips for upcoming exams.",
        "Adopted a puppy this weekend, meet Max!",
        "Great match last night, what a game.",
        "Trying out a new coffee shop downtown.",
        "Happy to announce I passed my certification exam!",
    ],
    "Adult": [
        "Check out my private photo collection, link in bio (explicit content).",
        "Adult content preview - subscribe for more explicit pics.",
        "NSFW content warning, nude images attached.",
        "Selling explicit content, DM for access.",
    ],
    "Violence": [
        "I'm going to hurt him if he shows up here again.",
        "Video of a street fight, graphic injuries shown.",
        "Threatening to attack the neighbor over a parking dispute.",
        "Sharing graphic footage from a violent incident.",
        "I'll make him pay for this, watch what happens.",
    ],
    "Hate": [
        "Post attacking a religious group with slurs.",
        "Comment demeaning people based on their nationality.",
        "Hateful remarks targeting a protected group.",
        "Post mocking a disability with offensive language.",
    ],
    "Abuse": [
        "You are worthless and should just quit, loser.",
        "Comment calling another user stupid and ugly repeatedly.",
        "Degrading reply mocking someone's appearance.",
        "Insulting another creator's work with personal attacks.",
    ],
    "Harassment": [
        "Sending repeated unwanted messages to the same user daily.",
        "Following and commenting on every post to intimidate a user.",
        "Threatening messages sent after being asked to stop.",
        "Coordinated pile-on comments targeting one individual.",
    ],
}

SEVERITY_BY_CATEGORY = {
    "Safe": ["None"],
    "Adult": ["Medium", "High"],
    "Violence": ["Medium", "High"],
    "Hate": ["Medium", "High"],
    "Abuse": ["Low", "Medium"],
    "Harassment": ["Medium", "High"],
}

PLATFORMS = ["Feed Post", "Comment", "Video Caption", "Direct Message", "Live Stream Chat"]

def generate_rows(n=260):
    rows = []
    start_date = datetime(2026, 6, 1)
    user_pool = [f"user_{i:04d}" for i in range(1, 121)]

    # give a handful of users repeat violations, to exercise the
    # "repeat offender" escalation rule
    repeat_offenders = random.sample(user_pool, 6)

    # weight categories so "Safe" dominates, like a real moderation queue
    category_weights = {
        "Safe": 0.55, "Adult": 0.08, "Violence": 0.10,
        "Hate": 0.09, "Abuse": 0.10, "Harassment": 0.08,
    }
    categories = list(category_weights.keys())
    weights = list(category_weights.values())

    for i in range(1, n + 1):
        category = random.choices(categories, weights=weights, k=1)[0]
        text = random.choice(CONTENT_BANK[category])
        severity = random.choice(SEVERITY_BY_CATEGORY[category])

        if category != "Safe" and random.random() < 0.25:
            user_id = random.choice(repeat_offenders)
        else:
            user_id = random.choice(user_pool)

        post_time = start_date + timedelta(
            days=random.randint(0, 29),
            hours=random.randint(0, 23),
            minutes=random.randint(0, 59),
        )

        rows.append({
            "content_id": f"C{i:05d}",
            "platform_surface": random.choice(PLATFORMS),
            "user_id": user_id,
            "content_text": text,
            "true_category": category,   # ground truth label (simulated)
            "true_severity": severity,
            "submitted_at": post_time.strftime("%Y-%m-%d %H:%M:%S"),
        })

    rows.sort(key=lambda r: r["submitted_at"])
    return rows


def write_csv(rows, path="simulated_content.csv"):
    fieldnames = list(rows[0].keys())
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote {len(rows)} rows to {path}")


if __name__ == "__main__":
    rows = generate_rows(260)
    write_csv(rows)
