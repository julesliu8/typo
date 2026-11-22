"""Read one bounded public Korpus DBP concordance sample with provenance.

Stores short KWIC windows and identifiers, not publication bodies. Use the
returned live session only to read individual target sentences for verification.
The portal's displayed sample is not a total hit count or a frequency corpus.
"""
import json
import re
from pathlib import Path
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

ENTRY = "https://sbmb.dbp.gov.my/korpusdbp/Search2.aspx"


def form_data(soup):
    return {x.get("name"): x.get("value", "")
            for x in soup.select("form input[name]") if x.get("type") == "hidden"}


def read_sample(word, outdir, pages=10):
    session = requests.Session()
    retry = Retry(total=3, status_forcelist=[500, 502, 503, 504],
                  allowed_methods=["GET", "POST"], backoff_factor=0.5)
    session.mount("https://", HTTPAdapter(max_retries=retry))
    session.headers["User-Agent"] = "TypologyResearch/1.0 (bounded concordance review)"
    response = session.get(ENTRY, timeout=30)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")
    payload = form_data(soup)
    payload.update({"ctl00$ContentPlaceHolder1$txtKata": word,
                    "ctl00$ContentPlaceHolder1$cmdSearch": "Cari"})
    response = session.post(urljoin(response.url, soup.select_one("form").get("action")),
                            data=payload, headers={"Referer": response.url}, timeout=40)
    response.raise_for_status()
    rows, seen = [], set()
    notes = []
    for page in range(1, pages + 1):
        soup = BeautifulSoup(response.text, "html.parser")
        found = []
        for row in soup.select("tr.rgRow, tr.rgAltRow"):
            link = row.select_one("[onclick*=viewKata]")
            if not link:
                continue
            match = re.search(r"viewKata\('([^']+)','([^']+)','([^']+)'\)", link["onclick"])
            if not match:
                continue
            cells = row.find_all("td", recursive=False)
            loc = "-".join(match.groups())
            if loc in seen:
                continue
            seen.add(loc)
            left, right = (cells[1].get_text(" ", strip=True), cells[3].get_text(" ", strip=True))
            record = {"query": word, "sample_page": page, "locator": loc,
                      "rank_displayed": cells[0].get_text(" ", strip=True),
                      "left_kwic": left, "match": link.get_text(" ", strip=True),
                      "right_kwic": right,
                      "source_metadata": cells[-1].get_text(" ", strip=True),
                      "popup_url": "https://sbmb.dbp.gov.my/korpusdbp/Popups/KataView2.aspx?loc=" + loc}
            rows.append(record)
            found.append(record)
        notes.append({"page": page, "unique_new_rows": len(found)})
        if page == pages:
            break
        next_link = next((a for a in soup.select("a[href*=__doPostBack]")
                          if a.get_text(strip=True) == str(page + 1)), None)
        if not next_link:
            break
        target = re.search(r"__doPostBack\('([^']+)','([^']*)'\)", next_link["href"])
        if not target:
            break
        payload = form_data(soup)
        payload.update({"__EVENTTARGET": target[1], "__EVENTARGUMENT": target[2]})
        response = session.post(urljoin(response.url, soup.select_one("form").get("action")),
                                data=payload, headers={"Referer": response.url}, timeout=40)
        response.raise_for_status()
    result = {"query": word, "date": "2026-11-19", "portal": ENTRY,
              "coverage": "bounded displayed concordance sample; KWIC screening only until separately reviewed",
              "frequency_limitation": "sample order may vary; displayed count is not a total frequency denominator",
              "rows_screened": len(rows), "pages": notes, "rows": rows}
    path = Path(outdir)
    path.mkdir(parents=True, exist_ok=True)
    (path / f"sample_{word}.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    return session, result


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("word")
    parser.add_argument("outdir")
    args = parser.parse_args()
    _, data = read_sample(args.word, args.outdir)
    print(args.word, data["rows_screened"], "unique KWIC rows", len(data["pages"]), "pages")
