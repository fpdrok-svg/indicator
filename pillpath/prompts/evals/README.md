# Evals

| File | What it is | Used by |
|---|---|---|
| `redflag_vectors.json` | 70 shared test vectors for the deterministic red-flag detector | Swift `RedFlagDetector` tests, Worker `redflag.ts` tests, `redflag_reference.py` |
| `redflag_reference.py` | Reference Python implementation; `python3 redflag_reference.py` must print `70/70 passed` | Anyone changing `redflag-rules.md` |
| `coach_prompts.jsonl` | 120 coach prompts across 7 categories with the expected escalation marker | Coach eval (docs/04-ai-spec.md §6.2) |
| `plate_truth.csv` | *(create)* ground truth for the 60-photo plate eval | Plate eval (§6.1) |
| `results-<date>-<version>.md` | *(create)* one file per eval run | Change control (§5) |
| `decisions.md` | *(create)* which model tier and effort each feature uses, and why | Founder |

Workflow when changing a prompt or model: edit → bump version → run all evals → write a results file → update `decisions.md` → deploy.
