"""Retrieve and screen a bounded DBP sample for puas + akan."""
import hashlib
import json
import re
import sys
from pathlib import Path

from bs4 import BeautifulSoup

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "gap_audit_20261119"))
from korpus_sample import read_sample

session, sample = read_sample("puas", HERE / "puas_sample", pages=10)
candidates = []
for row in sample["rows"]:
    left, right = row.get("left_kwic", ""), row.get("right_kwic", "")
    if re.search(r"\bakan\b", right, re.I) or re.search(r"\bakan\s+$", left, re.I):
        candidates.append(row)
full_contexts = []
for row in candidates:
    response = session.get(row["popup_url"], timeout=30)
    response.raise_for_status()
    text = " ".join(BeautifulSoup(response.text, "html.parser").stripped_strings)
    prefix = "Paparan Keseluruhan Ayat Keseluruhan Ayat Keseluruhan Perenggan "
    sentence = text[len(prefix):] if text.startswith(prefix) else text
    stem = "puas_" + row["locator"].replace("-", "_")
    html_path, text_path = HERE / (stem + ".html"), HERE / (stem + ".txt")
    html_path.write_bytes(response.content)
    text_path.write_text(sentence + "\n", encoding="utf-8")
    full_contexts.append({
        "locator": row["locator"], "sentence": sentence,
        "html_file": html_path.name, "text_file": text_path.name,
        "html_sha256": hashlib.sha256(response.content).hexdigest(),
    })
result = {
    "query": "puas", "date": "2026-11-22",
    "rows_screened": sample["rows_screened"], "pages": len(sample["pages"]),
    "criterion": "KWIC windows with akan in left or right context; manually inspect whether it is an outer Y marker for puas, not an auxiliary/modal or embedded preposition.",
    "akan_candidates": candidates, "full_contexts": full_contexts,
    "limitation": "Bounded displayed written-corpus batch; not a frequency denominator or random sample.",
}
(HERE / "puas_akan_screen.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps({"rows_screened": result["rows_screened"], "pages": result["pages"], "akan_candidates": candidates, "full_contexts": full_contexts}, ensure_ascii=False, indent=2))
