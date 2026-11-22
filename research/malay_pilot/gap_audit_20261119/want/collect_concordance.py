"""Bounded public DBP concordance inspection; retain short KWICs and metadata only."""
import argparse
import hashlib
import json
import re
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import requests
from bs4 import BeautifulSoup
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

ROOT = Path(__file__).resolve().parent
URL = "https://sbmb.dbp.gov.my/korpusdbp/Search2.aspx"


def form_data(soup):
    return {x["name"]: x.get("value", "") for x in soup.select('input[type="hidden"][name]')}


def clipped(text, length, last=False):
    words = text.split()
    return " ".join(words[-length:] if last else words[:length])


def collect(query):
    session = requests.Session()
    session.mount("https://", HTTPAdapter(max_retries=Retry(total=3, backoff_factor=0.5,
        status_forcelist=[429, 500, 502, 503, 504], allowed_methods=None)))
    response = session.get(URL, timeout=45)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")
    payload = form_data(soup)
    payload.update({"ctl00$ContentPlaceHolder1$txtKata": query,
                    "ctl00$ContentPlaceHolder1$cmdSearch": "Cari"})
    response = session.post(URL, data=payload, timeout=60)
    response.raise_for_status()
    records, pages = [], []
    for page in range(1, 11):
        soup = BeautifulSoup(response.text, "html.parser")
        text = soup.get_text(" ", strip=True)
        pager = re.search(r"Mukasurat\s+(\d+)\s+dari\s+(\d+),\s+baris\s+(\d+)\s+hingga\s+(\d+)\s+dari\s+(\d+)", text)
        pageinfo = dict(zip(["page", "pages", "first_row", "last_row", "displayed_rows"], map(int, pager.groups()))) if pager else {}
        rows = soup.select("tr.rgRow,tr.rgAltRow")
        pages.append({**pageinfo, "rows_retrieved": len(rows), "response_sha256": hashlib.sha256(response.content).hexdigest()})
        for row in rows:
            cells = row.find_all("td", recursive=False)
            if len(cells) < 5:
                continue
            hit = cells[2].find("a")
            match = re.search(r"viewKata\('([^']+)','([^']+)','([^']+)'\)", hit.get("onclick", "")) if hit else None
            if not match:
                continue
            title = cells[4].find("span")
            title_text = title.get_text(" ", strip=True) if title else ""
            metadata_raw = cells[4].get_text(" ", strip=True)
            before, after = metadata_raw.split(title_text, 1) if title_text else ("", metadata_raw)
            year = re.search(r",\s*(\d{4})\s*$", after)
            loc = "-".join(match.groups())
            records.append({
                "query": query, "page": page, "row_number": int(cells[0].get_text(strip=True)),
                "locator": loc, "docid": match.group(1), "hitnum": int(match.group(2)),
                "left_kwic": clipped(cells[1].get_text(" ", strip=True), 12, last=True),
                "hit": cells[2].get_text(" ", strip=True),
                "right_kwic": clipped(cells[3].get_text(" ", strip=True), 16),
                "author": before.strip().rstrip("."), "work": title_text.rstrip("."),
                "category": after[:year.start()].strip(" ., ") if year else after.strip(" ., "),
                "year": int(year.group(1)) if year else None,
                "metadata_raw": metadata_raw,
            })
        print(query, "page", page, "rows", len(rows), flush=True)
        if not rows or page >= pageinfo.get("pages", page) or len(records) >= 100:
            break
        wanted = str(page + 1)
        link = next((a for a in soup.select("a[href]") if a.get_text(" ", strip=True) == wanted and "__doPostBack" in a.get("href", "")), None)
        if not link:
            pages[-1]["pagination_error"] = "Next numbered page link absent"
            break
        event = re.search(r"__doPostBack\('([^']+)','([^']*)'\)", link["href"])
        payload = form_data(soup)
        payload.update({"__EVENTTARGET": event.group(1), "__EVENTARGUMENT": event.group(2)})
        try:
            response = session.post(URL, data=payload, timeout=60)
            response.raise_for_status()
        except requests.RequestException as error:
            pages[-1]["pagination_error"] = type(error).__name__ + ": " + str(error)
            break
    result = {
        "query": query, "accessed_at": datetime.now(ZoneInfo("Asia/Shanghai")).isoformat(),
        "search_url": URL, "maximum_requested_rows": 100,
        "actual_rows_retrieved": len(records), "unique_locators": len({r["locator"] for r in records}),
        "pages": pages, "records": records,
        "scope_note": "Bounded interface sample only. Displayed rows do not establish corpus-wide frequency. KWICs are clipped to at most 12 left/16 right words; complete pages are not retained. Every retained row still requires linguistic review.",
    }
    (ROOT / f"{query}_kwic.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(query, "TOTAL", len(records), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("query", choices=["mahu", "hendak", "ingin", "mengingini", "menginginkan"])
    collect(parser.parse_args().query)
