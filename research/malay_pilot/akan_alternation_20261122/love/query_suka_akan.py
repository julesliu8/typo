import json
import sys
from pathlib import Path
import requests
from bs4 import BeautifulSoup

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from search_phrases import post_search, parse_rows

session = requests.Session()
session.headers["User-Agent"] = "TypologyResearch/1.0 (bounded construction audit)"
response = post_search(session, "suka akan")
rows = parse_rows(BeautifulSoup(response.text, "html.parser"), "suka akan")
for row in rows:
    try:
        r = session.get(row["popup_url"], timeout=25)
        r.raise_for_status()
        soup = BeautifulSoup(r.text, "html.parser")
        raw = " ".join(soup.stripped_strings)
        prefix = "Paparan Keseluruhan Ayat Keseluruhan Ayat Keseluruhan Perenggan "
        row["full_sentence"] = raw[len(prefix):] if raw.startswith(prefix) else raw
        row["popup_status"] = "success"
    except Exception as e:
        row["popup_status"] = f"failed: {type(e).__name__}: {e}"
(HERE / "suka_akan.json").write_text(json.dumps({"query": "suka akan", "count": len(rows), "rows": rows}, ensure_ascii=False, indent=2) + "\n")
print("suka akan", len(rows), "first-page rows")
for row in rows:
    print(row["locator"], row.get("full_sentence"), "|", row["source_metadata"])
