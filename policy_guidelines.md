# Content Moderation Policy Guidelines (Practice Project)

These are simplified, self-authored moderation guidelines used to classify simulated
user-generated content for this practice project. They are inspired by common
industry Trust & Safety category structures but are **not copied from any real
company's internal policy**.

## Categories

| Category | Definition |
|---|---|
| Safe | No policy violation. General, everyday content. |
| Adult | Sexual or nudity-related content not suitable for all audiences. |
| Violence | Depicts, threatens, or glorifies physical harm or graphic violence. |
| Hate | Attacks or demeans a person/group based on a protected characteristic. |
| Abuse | Targeted insults, degradation, or bullying directed at an individual. |
| Harassment | Repeated unwanted contact, threats, or intimidation of a person. |

## Decision Outcomes

- **Allow** — Content is Safe, or borderline but within policy tolerance.
- **Restrict** — Content violates policy but does not require escalation
  (e.g., age-gate, remove from recommendations, apply a warning label).
- **Escalate** — Content is high-severity, ambiguous, or repeat-offender related
  and is sent to a senior reviewer for a final decision.

## Escalation Triggers

A case is escalated when any of the following are true:
1. Classifier confidence is below the review threshold (ambiguous signal).
2. The predicted category is Violence, Hate, or Harassment **and** severity is High.
3. The same user has 2 or more prior violations in the dataset (repeat offender).

## Notes

Classification in `classify.py` is done with a transparent, rule-based keyword and
severity-scoring approach (not a black-box ML model) so that every decision can be
traced back to the exact policy rule that produced it — mirroring how early-stage
moderation queues often work before a full ML pipeline is introduced.
