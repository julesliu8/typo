"""Capture the full context for the senang akan KWIC false positive."""
import hashlib
import json
import sys
from pathlib import Path

from bs4 import BeautifulSoup

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "gap_audit_20261119"))
from korpus_sample import read_sample

LOCATOR = "116998-1-F"
session, _ = read_sample("senang", HERE / "session", pages=1)
url = "https://sbmb.dbp.gov.my/korpusdbp/Popups/KataView2.aspx?loc=" + LOCATOR
response = session.get(url, timeout=30)
response.raise_for_status()
soup = BeautifulSoup(response.text, "html.parser")
text = " ".join(soup.stripped_strings)
prefix = "Paparan Keseluruhan Ayat Keseluruhan Ayat Keseluruhan Perenggan "
sentence = text[len(prefix):] if text.startswith(prefix) else text
html_path = HERE / "senang_116998_1_F.html"
text_path = HERE / "senang_116998_1_F.txt"
html_path.write_bytes(response.content)
text_path.write_text(sentence + "\n", encoding="utf-8")
metadata = {
    "query": "senang",
    "locator": LOCATOR,
    "source_metadata": "AZRIANI AB. RAHMAN, MOHD ISMAIL IBRAHIM. GADISKU BACALAH. Wanita, 2011",
    "url": url,
    "sentence": sentence,
    "html_sha256": hashlib.sha256(response.content).hexdigest(),
    "text_sha256": hashlib.sha256((sentence + "\n").encode()).hexdigest(),
    "interpretation": "Exclude: senang means an easy/prosperous time in semasa senang; akan is a future/modal adverb modifying sentiasa bersama, not a Y marker selected by senang.",
}
(HERE / "senang_116998_1_F.json").write_text(json.dumps(metadata, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps(metadata, ensure_ascii=False, indent=2))
