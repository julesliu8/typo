"""Capture selected complete Korpus DBP sentences with suka akan."""
import hashlib
import json
from pathlib import Path
import sys
from urllib.parse import quote

from bs4 import BeautifulSoup

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "gap_audit_20261119"))
from korpus_sample import read_sample

OUT = HERE / "suka"
OUT.mkdir(parents=True, exist_ok=True)
LOCATORS = {
    "118383-0-F": "AZHAR SALLEH. Kata Adjektif Perasaan. 2016",
    "119253-52-F": "ROZNINAH ABD. AZIB. Berikan Kami Kasih Sayang. Sastera, 2020",
    "119044-0-F": "candidate in menggemari batch; inspect portal metadata",
}

session, sample = read_sample("suka", OUT, pages=10)
rows = {row["locator"]: row for row in sample["rows"]}
first_batch = json.loads((HERE / "sample_suka.json").read_text())
rows.update({row["locator"]: row for row in first_batch["rows"]})
adjacent_batch = json.loads((HERE.parent / "gap_audit_20261119" / "like" / "sample_menggemari.json").read_text())
rows.update({row["locator"]: row for row in adjacent_batch["rows"]})
manifest = []
for locator, known_metadata in LOCATORS.items():
    row = rows.get(locator, {})
    popup_url = row.get("popup_url") or (
        "https://sbmb.dbp.gov.my/korpusdbp/Popups/KataView2.aspx?loc=" + quote(locator)
    )
    response = session.get(popup_url, timeout=30)
    response.raise_for_status()
    text = " ".join(BeautifulSoup(response.text, "html.parser").stripped_strings)
    sentence = text.split("Keseluruhan Perenggan", 1)[-1].strip()
    html_path = OUT / f"suka_{locator}.html"
    text_path = OUT / f"suka_{locator}.txt"
    html_path.write_bytes(response.content)
    text_path.write_text(sentence + "\n")
    manifest.append({
        "query": "suka", "locator": locator,
        "source_metadata": row.get("source_metadata", known_metadata),
        "popup_url": popup_url, "sentence": sentence,
        "html_file": str(html_path.relative_to(HERE)),
        "text_file": str(text_path.relative_to(HERE)),
        "html_sha256": hashlib.sha256(response.content).hexdigest(),
        "text_sha256": hashlib.sha256((sentence + "\n").encode()).hexdigest(),
    })
(OUT / "positive_manifest.json").write_text(
    json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")
for item in manifest:
    print(json.dumps(item, ensure_ascii=False))
