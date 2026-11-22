"""Bounded DBP Korpus phrase searches for LOVE predicates followed by akan."""
import hashlib
import json
import re
import time
from pathlib import Path
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

HERE = Path(__file__).resolve().parent
ENTRY = "https://sbmb.dbp.gov.my/korpusdbp/Search2.aspx"
PHRASES = ["cinta akan", "sayang akan", "mencintai akan",
           "menyayangi akan", "mengasihi akan"]


def hidden(soup):
    return {i.get("name"): i.get("value", "")
            for i in soup.select("form input[name][type=hidden]")}


def post_search(session, phrase):
    r = session.get(ENTRY, timeout=30)
    r.raise_for_status()
    soup = BeautifulSoup(r.text, "html.parser")
    form = soup.select_one("form")
    data = hidden(soup)
    data.update({"ctl00$ContentPlaceHolder1$txtKata": phrase,
                 "ctl00$ContentPlaceHolder1$cmdSearch": "Cari"})
    r = session.post(urljoin(r.url, form.get("action")), data=data,
                     headers={"Referer": r.url}, timeout=40)
    r.raise_for_status()
    return r


def parse_rows(soup, phrase):
    rows = []
    for tr in soup.select("tr.rgRow, tr.rgAltRow"):
        a = tr.select_one("[onclick*=viewKata]")
        if not a:
            continue
        m = re.search(r"viewKata\('([^']+)','([^']+)','([^']+)'\)", a.get("onclick", ""))
        if not m:
            continue
        cells = tr.find_all("td", recursive=False)
        loc = "-".join(m.groups())
        rows.append({"phrase_query": phrase, "locator": loc,
                     "left_kwic": cells[1].get_text(" ", strip=True),
                     "matched_text": a.get_text(" ", strip=True),
                     "right_kwic": cells[3].get_text(" ", strip=True),
                     "source_metadata": cells[-1].get_text(" ", strip=True),
                     "popup_url": "https://sbmb.dbp.gov.my/korpusdbp/Popups/KataView2.aspx?loc=" + loc})
    return rows


def main():
    report = {"date": "2026-11-22", "portal": ENTRY,
              "scope": "One displayed result page per literal two-word query; not a frequency sample.",
              "queries": []}
    sessions = {}
    for phrase in PHRASES:
        session = requests.Session()
        session.headers["User-Agent"] = "TypologyResearch/1.0 (bounded construction audit)"
        item = {"phrase": phrase}
        try:
            r = post_search(session, phrase)
            sessions[phrase] = session
            soup = BeautifulSoup(r.text, "html.parser")
            rows = parse_rows(soup, phrase)
            item.update({"status": "success", "rows_on_first_page": len(rows), "rows": rows})
        except Exception as e:
            item.update({"status": "failed", "error": f"{type(e).__name__}: {e}"})
            rows = []
        report["queries"].append(item)
        (HERE / "phrase_searches.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
        print(phrase, item["status"], len(rows), flush=True)
        time.sleep(0.5)

    for item in report["queries"]:
        if item.get("status") != "success":
            continue
        session = sessions[item["phrase"]]
        for row in item["rows"]:
            try:
                r = session.get(row["popup_url"], timeout=25)
                r.raise_for_status()
            except requests.RequestException:
                row["popup_status"] = "failed"
                continue
            soup = BeautifulSoup(r.text, "html.parser")
            txt = " ".join(soup.stripped_strings)
            prefix = "Paparan Keseluruhan Ayat Keseluruhan Ayat Keseluruhan Perenggan "
            sentence = txt[len(prefix):] if txt.startswith(prefix) else txt
            row["full_sentence"] = sentence
            row["popup_status"] = "success"
            row["popup_sha256"] = hashlib.sha256(r.content).hexdigest()
            snapshot = {"locator": row["locator"], "source_metadata": row["source_metadata"],
                        "popup_url": row["popup_url"], "full_sentence": sentence,
                        "popup_sha256": row["popup_sha256"]}
            out = HERE / (row["phrase_query"].replace(" ", "_") + "_" + row["locator"] + ".json")
            out.write_text(json.dumps(snapshot, ensure_ascii=False, indent=2) + "\n")
        (HERE / "phrase_searches.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")


if __name__ == "__main__":
    main()
