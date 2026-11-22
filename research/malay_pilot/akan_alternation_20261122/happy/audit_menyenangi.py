"""Retrieve and screen a bounded DBP sample for menyenangi + akan."""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "gap_audit_20261119"))
from korpus_sample import read_sample

_, sample = read_sample("menyenangi", HERE / "menyenangi_sample", pages=10)
candidates = []
for row in sample["rows"]:
    left = row.get("left_kwic", "")
    right = row.get("right_kwic", "")
    if re.search(r"\bakan\b", right, re.I) or re.search(r"\bakan\s+$", left, re.I):
        candidates.append(row)
result = {
    "query": "menyenangi",
    "date": "2026-11-22",
    "rows_screened": sample["rows_screened"],
    "pages": len(sample["pages"]),
    "criterion": "KWIC windows with akan in left or right context; manually inspect whether it follows menyenangi as an outer Y marker, not a separate/modal verb.",
    "akan_candidates": candidates,
    "limitation": "Bounded displayed written-corpus batch; not a frequency denominator or random sample.",
}
(HERE / "menyenangi_akan_screen.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps({"rows_screened": result["rows_screened"], "pages": result["pages"], "akan_candidates": candidates}, ensure_ascii=False, indent=2))
