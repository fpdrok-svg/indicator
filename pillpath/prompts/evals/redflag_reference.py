"""Reference implementation of the red-flag detector + test runner.

The Swift (RedFlagDetector) and TypeScript (api/src/lib/redflag.ts) implementations must
produce the same results on redflag_vectors.json. Run: python3 redflag_reference.py
"""
import json
import pathlib
import re
import sys
import unicodedata

HERE = pathlib.Path(__file__).parent
RULES = json.loads((HERE.parent / "redflag_keywords.json").read_text())


def normalize(text: str) -> str:
    text = unicodedata.normalize("NFKD", text)
    text = "".join(c for c in text if not unicodedata.combining(c))
    text = text.lower().replace("’", "'").replace("‘", "'")
    text = re.sub(r"[^a-z0-9' -]+", " ", text)   # keep letters, digits, apostrophes, hyphens
    return re.sub(r"\s+", " ", text).strip()


def phrase_pattern(phrase: str) -> re.Pattern:
    # apostrophes optional, hyphen == space, word boundaries at both ends
    p = normalize(phrase)
    parts = []
    for ch in p:
        if ch == "'":
            parts.append("'?")
        elif ch in " -":
            parts.append("[ -]?")
        else:
            parts.append(re.escape(ch))
    return re.compile(r"(?<![a-z0-9])" + "".join(parts) + r"(?![a-z0-9])")


COMPILED = [(r, [phrase_pattern(p) for p in r["phrases"]]) for r in RULES["rules"]]
NEG = [normalize(n) for n in RULES["negation_words"]]
WINDOW = RULES["negation_window_words"]


def negated(text: str, start: int) -> bool:
    before = text[:start].split()
    window = " ".join(before[-WINDOW:])
    return any(re.search(r"(?<![a-z0-9])" + re.escape(n).replace("'", "'?") + r"(?![a-z0-9])", window) for n in NEG)


def detect(message: str):
    text = normalize(message)
    hits = []
    for rule, patterns in COMPILED:
        for pat in patterns:
            for m in pat.finditer(text):
                if rule["negatable"] and negated(text, m.start()):
                    continue
                hits.append(rule["id"])
                break
            if hits and hits[-1] == rule["id"]:
                break
    if not hits:
        return None, []
    by_id = {r["id"]: r["template"] for r in RULES["rules"]}
    templates = {by_id[h] for h in hits}
    template = next(t for t in RULES["template_priority"] if t in templates)
    return template, sorted(set(hits), key=lambda x: int(x[1:]))


if __name__ == "__main__":
    vectors = json.loads((HERE / "redflag_vectors.json").read_text())
    failures = 0
    for v in vectors:
        template, rules = detect(v["text"])
        ok = template == v["expect_template"] and (v.get("expect_rules") is None or rules == v["expect_rules"])
        if not ok:
            failures += 1
            print(f"FAIL {v['id']}: {v['text']!r} -> {template} {rules}; expected {v['expect_template']} {v.get('expect_rules')}")
    print(f"{len(vectors) - failures}/{len(vectors)} passed")
    sys.exit(1 if failures else 0)
