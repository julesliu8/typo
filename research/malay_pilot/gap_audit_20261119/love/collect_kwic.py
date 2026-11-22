"""Targeted public Korpus DBP LOVE-frame audit, not corpus export.
Save only bounded KWIC, bibliographic metadata, and locators.
"""
import json,re,time
from pathlib import Path
from urllib.parse import urljoin
import requests
from bs4 import BeautifulSoup

HERE=Path(__file__).resolve().parent
BASE='https://sbmb.dbp.gov.my/korpusdbp/'
SEARCH=BASE+'Search2.aspx'
DATE='2026-11-19'
TERMS=['cinta','mencintai','sayang','menyayangi','kasih','mengasihi']
NOTICE='Korpus DBP — Hasil Prosesan Korpus DBP. Hak Cipta Terpelihara Dewan Bahasa dan Pustaka dan penerbit sumber. Research working copy; not an open corpus redistribution.'

def formdata(p):
    return {i.get('name'):i.get('value','') for i in p.find('form').find_all('input') if i.get('name') and i.get('type') in ('hidden','text')}

def request(session, method, url, **kw):
    for attempt in range(3):
        try:
            r=session.request(method,url,timeout=25,**kw)
            r.raise_for_status()
            return r
        except requests.RequestException:
            if attempt==2:raise
            time.sleep(1)

def query(term):
    s=requests.Session()
    r=request(s,'GET',SEARCH)
    p=BeautifulSoup(r.text,'html.parser')
    d=formdata(p);d['ctl00$ContentPlaceHolder1$txtKata']=term;d['ctl00$ContentPlaceHolder1$cmdSearch']='Cari'
    r=request(s,'POST',r.url,data=d);p=BeautifulSoup(r.text,'html.parser')
    records=[];pages=[];fail=None
    for pg in range(1,11):
        pageinfo=p.select_one('tfoot .rgInfoPart')
        pageinfo=pageinfo.get_text(' ',strip=True) if pageinfo else ''
        page_records=[]
        for tr in p.select('tr.rgRow,tr.rgAltRow'):
            a=tr.select_one('a[id*=lnkKata]')
            if not a:continue
            cells=tr.find_all('td',recursive=False)
            if len(cells)<5:continue
            left=cells[1].get_text(' ',strip=True);target=cells[2].get_text(' ',strip=True);right=cells[3].get_text(' ',strip=True)
            m=re.search(r"viewKata\('([^']+)','([^']+)','([^']+)'",a.get('onclick',''))
            if not m:continue
            docid,hitnum,mode=m.groups();loc=f'{docid}-{hitnum}-{mode}'
            meta=cells[4].get_text(' ',strip=True);title=cells[4].find('span')
            title=title.get_text(' ',strip=True) if title else None
            y=re.search(r'\b(1[89]\d\d|20\d\d)\b',meta)
            row={
                'query':term,'query_date':DATE,'query_page':pg,'display_rank':cells[0].get_text(' ',strip=True),
                'docid':docid,'hitnum':hitnum,'mode':mode,'loc':loc,
                'popup_url':BASE+'Popups/KataView2.aspx?loc='+loc,
                'kwic_left_6': ' '.join(left.split()[-6:]),'matched_token':target,'kwic_right_10':' '.join(right.split()[:10]),
                'source_metadata_verbatim':meta,'source_title':title,'source_year':int(y.group()) if y else None,
                'audit_status':'awaiting_manual_review','predicate_use':None,'content_type':None,'outer_frame':None,
                'notice':NOTICE,
            }
            page_records.append(row)
        records.extend(page_records);pages.append({'page':pg,'displayed_pager':pageinfo,'records_retrieved':len(page_records)})
        if not page_records or pg==10:break
        anchor=next((a for a in p.select('tfoot a') if a.get_text(' ',strip=True)==str(pg+1)),None)
        if not anchor:break
        m=re.search(r"__doPostBack\('([^']+)','([^']*)'",anchor.get('href',''))
        if not m:fail='Next-page anchor did not expose a postback.';break
        d=formdata(p);d['__EVENTTARGET']=m.group(1);d['__EVENTARGUMENT']=m.group(2)
        r=request(s,'POST',r.url,data=d);p=BeautifulSoup(r.text,'html.parser')
    report={'query':term,'query_date':DATE,'query_url':SEARCH,'maximum_public_sample':100,'records_retrieved':len(records),'unique_locators':len({x['loc'] for x in records}),'pages':pages,'retrieval_limitation':fail,'ranking_note':'Repeated queries can return different 100-hit samples/order; these are the 10 pages of one session, not a random representative sample or all corpus hits.','notice':NOTICE,'records':records}
    (HERE/f'{term}_kwic_audit.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    print(term,len(records),'records',len(pages),'pages',flush=True)
    return s,report

if __name__=='__main__':
    for term in TERMS:
        if (HERE/f'{term}_kwic_audit.json').exists():
            print(term,'existing log retained; use a new filename for a new sample',flush=True)
            continue
        query(term)
