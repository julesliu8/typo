"""Retrieve and screen a bounded DBP sample for berpuas hati + akan."""
import json
import hashlib
import re
import sys
from pathlib import Path

from bs4 import BeautifulSoup

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "gap_audit_20261119"))
from korpus_sample import read_sample

session, sample = read_sample("berpuas", HERE / "berpuas_sample", pages=10)
candidates = []
for row in sample["rows"]:
    left = row.get("left_kwic", "")
    right = row.get("right_kwic", "")
    if re.search(r"\bakan\b", right, re.I) or re.search(r"\bakan\s+$", left, re.I):
        candidates.append(row)
full_contexts = []
for row in candidates:
    response = session.get(row["popup_url"], timeout=30)
    response.raise_for_status()
    text = " ".join(BeautifulSoup(response.text, "html.parser").stripped_strings)
    prefix = "Paparan Keseluruhan Ayat Keseluruhan Ayat Keseluruhan Perenggan "
    sentence = text[len(prefix):] if text.startswith(prefix) else text
    stem = "berpuas_" + row["locator"].replace("-", "_")
    html_path, text_path = HERE / (stem + ".html"), HERE / (stem + ".txt")
    html_path.write_bytes(response.content)
    text_path.write_text(sentence + "\n", encoding="utf-8")
    full_contexts.append({
        "locator": row["locator"],
        "sentence": sentence,
        "html_file": html_path.name,
        "text_file": text_path.name,
        "html_sha256": hashlib.sha256(response.content).hexdigest(),
    })
result = {
    "query": "berpuas",
    "date": "2026-11-22",
    "rows_screened": sample["rows_screened"],
    "pages": len(sample["pages"]),
    "criterion": "KWIC windows with akan in left or right context; manually inspect whether it follows berpuas hati as an outer Y marker, not a separate/modal verb.",
    "akan_candidates": candidates,
    "full_contexts": full_contexts,
    "limitation": "Bounded displayed written-corpus batch; not a frequency denominator or random sample.",
}
(HERE / "berpuas_akan_screen.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps({"rows_screened": result["rows_screened"], "pages": result["pages"], "akan_candidates": candidates}, ensure_ascii=False, indent=2))
