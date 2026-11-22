"""Search exact HAPPY-form + akan phrases and capture first-page hits."""
import hashlib
import json
import re
import sys
import time
from pathlib import Path

import requests
from bs4 import BeautifulSoup

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "gap_audit_20261119"))
from korpus_sample import read_sample

QUERIES = ["gembira akan", "bahagia akan", "senang akan", "seronok akan", "menyenangi akan"]
OUT = HERE / "exact_phrase_results"
OUT.mkdir(parents=True, exist_ok=True)
all_results = []

for query in QUERIES:
    item = {"query": query, "pages_requested": 1, "hits": [], "errors": []}
    try:
        session, sample = read_sample(query, OUT, pages=1)
        item["rows_retrieved"] = sample["rows_screened"]
        item["result_page"] = sample["pages"]
        for row in sample["rows"]:
            hit = dict(row)
            try:
                response = session.get(row["popup_url"], timeout=30)
                response.raise_for_status()
                soup = BeautifulSoup(response.text, "html.parser")
                popup = " ".join(soup.stripped_strings)
                prefix = "Paparan Keseluruhan Ayat Keseluruhan Ayat Keseluruhan Perenggan "
                sentence = popup[len(prefix):] if popup.startswith(prefix) else popup
                stem = re.sub(r"[^A-Za-z0-9_-]+", "_", query) + "_" + row["locator"].replace("-", "_")
                html_path, text_path = OUT / (stem + ".html"), OUT / (stem + ".txt")
                html_path.write_bytes(response.content)
                text_path.write_text(sentence + "\n", encoding="utf-8")
                hit["full_sentence"] = sentence
                hit["html_file"] = html_path.name
                hit["text_file"] = text_path.name
                hit["html_sha256"] = hashlib.sha256(response.content).hexdigest()
            except Exception as exc:
                hit["popup_error"] = str(exc)
            item["hits"].append(hit)
            time.sleep(0.3)
    except Exception as exc:
        item["errors"].append(str(exc))
        item["rows_retrieved"] = 0
    all_results.append(item)
    (HERE / "exact_akan_phrase_audit.json").write_text(
        json.dumps(all_results, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(query, "rows", item.get("rows_retrieved"), "opened", sum("full_sentence" in x for x in item["hits"]), "errors", item["errors"], flush=True)

print(json.dumps(all_results, ensure_ascii=False, indent=2))
