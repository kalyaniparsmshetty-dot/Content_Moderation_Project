# Content Moderation & Policy Classification (Personal / Practice Project)

A self-contained practice project simulating a content-moderation review queue.
All data is **synthetic** — no real user content or platform data was used.

## What this project does
1. **Generates** a simulated dataset of 260 user-generated posts across
   6 policy categories (`generate_dataset.py`).
2. **Classifies** each post using a transparent, rule-based keyword/severity
   scoring model (`classify.py`), following the guidelines in
   `policy_guidelines.md`.
3. **Applies moderation decisions** — Allow / Restrict / Escalate — based on
   category, severity, classifier confidence, and repeat-offender history.
4. **Outputs an auditable log** (`moderation_log.csv`) where every decision
   can be traced back to the exact rule that produced it, plus a run summary
   (`moderation_summary.md`).

## How to run
```bash
python generate_dataset.py   # creates simulated_content.csv
python classify.py           # creates moderation_log.csv + moderation_summary.md
```

## Files
| File | Purpose |
|---|---|
| `policy_guidelines.md` | The moderation categories, decision outcomes, and escalation rules used |
| `generate_dataset.py` | Builds the synthetic UGC dataset |
| `simulated_content.csv` | Generated dataset (input) |
| `classify.py` | Rule-based classifier + decision engine |
| `moderation_log.csv` | Full audit trail of every classification and decision |
| `moderation_summary.md` | Run-level accuracy, escalation rate, and category breakdown |

## Sample result
On the generated dataset: **98.1% accuracy** against ground-truth labels,
**16.5% escalation rate**, with every non-Safe decision documented with a reason.

## Notes on honesty
This project does **not** claim to have moderated real user content for any
company. It's a practice exercise built to demonstrate the underlying skills —
policy-based classification, decision logic, accuracy tracking, and
escalation handling — that a real moderation role requires.
