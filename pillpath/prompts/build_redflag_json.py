"""Generate redflag_keywords.json from redflag-rules.md (sections 1-2).

Run after editing redflag-rules.md:  python3 build_redflag_json.py
The iOS app bundles the JSON (Resources/redflag_keywords.json) and the Worker imports it.
"""
import json
import pathlib
import re

HERE = pathlib.Path(__file__).parent
md = (HERE / "redflag-rules.md").read_text()

templates = dict(re.findall(r"^\| (R\d+) \| .*? \| `(\w+)` \|$", md, re.M))
negations = ["no", "not", "never", "without", "don't have", "dont have", "isn't", "wasn't", "denies"]
rules = []
for rid, body in re.findall(r"^- \*\*(R\d+)(?: \(no negation\))?:\*\* (.+)$", md, re.M):
    phrases = [p.strip() for p in body.split("·") if p.strip()]
    rules.append({
        "id": rid,
        "template": templates[rid],
        "negatable": rid != "R7",
        "phrases": phrases,
    })

out = {
    "version": "redflag-v1",
    "negation_words": negations,
    "negation_window_words": 3,
    "template_priority": ["CRISIS", "URGENT", "POISON", "ED", "REFER"],
    "severe_side_effect_types": ["nausea", "vomiting", "diarrhea", "stomach_pain", "dizziness"],
    "rules": rules,
}
assert len(rules) == 13 and all(r["phrases"] for r in rules), "parse failed"
(HERE / "redflag_keywords.json").write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n")
print(f"wrote {len(rules)} rules, {sum(len(r['phrases']) for r in rules)} phrases")
