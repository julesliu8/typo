"""Read only selected sentence candidates after a bounded KWIC audit."""
import hashlib,json,time
from pathlib import Path
import requests
from bs4 import BeautifulSoup
HERE=Path(__file__).resolve().parent
BASE='https://sbmb.dbp.gov.my/korpusdbp/'
CANDIDATES={
 'mencintai':['89587-0-F','119485-4-F','77510-0-F','94433-0-F','117263-0-F','118781-1-F','485-1-F','75413-0-F','119612-0-F','118711-2-F','62927-0-F'],
 'mengasihi':['119381-0-F','98021-2-F','97366-4-F','119257-2-F','116883-1-F','97648-18-F'],
 'menyayangi':['117263-2-F','119031-0-F','119125-0-F','47916-0-F','118201-1-F','78363-0-F'],
 'cinta':['45073-1-F','20385-0-F','73120-0-F','119224-0-F','119136-0-F','119191-12-F','88766-0-F','96999-0-F'],
 'Kasih':['97671-102-F','97735-28-F'],
 'sayang':['97821-2-F','118701-62-F','49848-0-F','119287-20-F','47923-0-F','96824-0-F'],
}
DEST=HERE/'candidate_sentences.json'
records=json.loads(DEST.read_text()) if DEST.exists() else []
failures=[]

def req(s,method,u,**kw):
    for attempt in range(3):
        try:
            r=s.request(method,u,timeout=25,**kw);r.raise_for_status();return r
        except requests.RequestException:
            if attempt==2:raise
            time.sleep(1)

for word,locs in CANDIDATES.items():
    remaining=[loc for loc in locs if (word,loc) not in {(x['query'],x['locator']) for x in records if x.get('source_response_html_sha256')}]
    if not remaining:continue
    s=requests.Session();s.headers['User-Agent']='TypologyResearch/1.0 (bounded concordance review)'
    try:
        r=req(s,'GET',BASE+'Search2.aspx');p=BeautifulSoup(r.text,'html.parser')
        d={i['name']:i.get('value','') for i in p.select('form input[name][type=hidden]')};d['ctl00$ContentPlaceHolder1$txtKata']=word;d['ctl00$ContentPlaceHolder1$cmdSearch']='Cari';r=req(s,'POST',r.url,data=d)
    except Exception as e:
        failures.append({'query':word,'stage':'initiate live query session','error':str(e)});print(word,'INIT FAILED',str(e),flush=True);continue
    lookup={x['locator']:x for x in json.loads((HERE/f'sample_{word}.json').read_text())['rows']}
    for loc in remaining:
        u=BASE+'Popups/KataView2.aspx?loc='+loc
        try:
            rr=req(s,'GET',u);pp=BeautifulSoup(rr.text,'html.parser');text=pp.get_text(' ',strip=True)
            prefix='Paparan Keseluruhan Ayat Keseluruhan Ayat Keseluruhan Perenggan '
            sentence=text[len(prefix):] if text.startswith(prefix) else text
            if 'Server Error' in sentence:raise ValueError('Server error inside sentence response')
            rec={'query':word,'locator':loc,'query_date':'2026-11-19','source_metadata':lookup[loc]['source_metadata'],'popup_url':u,'view_mode':'Keseluruhan Ayat (full sentence)','source_sentence':sentence,'sentence_sha256':hashlib.sha256(sentence.encode()).hexdigest(),'source_response_html_sha256':hashlib.sha256(rr.content).hexdigest(),'notice':'Korpus DBP — Hasil Prosesan Korpus DBP. Hak Cipta Terpelihara Dewan Bahasa dan Pustaka dan penerbit sumber. Research working copy.'}
            records=[x for x in records if (x['query'],x['locator'])!=(word,loc)];records.append(rec);DEST.write_text(json.dumps(records,ensure_ascii=False,indent=2)+'\n')
            print(word,loc,lookup[loc]['source_metadata'],'\n',sentence,'\n',flush=True)
        except Exception as e:
            failures.append({'query':word,'locator':loc,'stage':'selected sentence','error':str(e)});print(word,loc,'FAILED',str(e),flush=True)
(HERE/'candidate_capture_failures.json').write_text(json.dumps(failures,ensure_ascii=False,indent=2)+'\n')
