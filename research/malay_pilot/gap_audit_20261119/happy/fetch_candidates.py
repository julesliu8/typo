"""Validate selected short sentences through the public DBP popup."""
import json,hashlib
from pathlib import Path
from urllib.parse import urljoin
import requests
from bs4 import BeautifulSoup
HERE=Path(__file__).resolve().parent
(HERE/'candidates').mkdir(exist_ok=True)
ENTRY='https://sbmb.dbp.gov.my/korpusdbp/Search2.aspx'
locs={'senang':['97641-12-F','97832-9-F','119471-27-F','97947-8-F'],
'bahagia':['97644-10-F'], 'seronok':['97776-1-F','19266-0-F'],
'gembira':['97832-5-F','53086-0-F','90011-0-F']}
manifest=[]
for word,items in locs.items():
 try:
  s=requests.Session();s.headers['User-Agent']='Mozilla/5.0 (research concordance review)'
  r=s.get(ENTRY,timeout=20);r.raise_for_status();b=BeautifulSoup(r.text,'html.parser');f=b.select_one('form')
  d={x.get('name'):x.get('value','') for x in f.select('input[name]') if x.get('type')=='hidden'}
  d.update({'ctl00$ContentPlaceHolder1$txtKata':word,'ctl00$ContentPlaceHolder1$cmdSearch':'Cari'})
  r=s.post(urljoin(r.url,f.get('action')),data=d,headers={'Referer':r.url,'Origin':'https://sbmb.dbp.gov.my'},timeout=25);r.raise_for_status()
 except requests.RequestException as e:
  print(word,'INIT_FAILED',str(e),flush=True);continue
 for loc in items:
  u='https://sbmb.dbp.gov.my/korpusdbp/Popups/KataView2.aspx?loc='+loc
  p=HERE/'candidates'/('korpus_'+loc.replace('-','_')+'.html')
  try:
   r=s.get(u,timeout=20);r.raise_for_status();b=BeautifulSoup(r.text,'html.parser');t=b.select_one('.article').get_text(' ',strip=True)
   print(word,loc,t,flush=True);p.write_bytes(r.content);p.with_suffix('.txt').write_text(t+'\n')
   manifest.append({'query':word,'locator':loc,'url':u,'access_date':'2026-11-19','local_file':str(p.relative_to(HERE)),'sha256':hashlib.sha256(r.content).hexdigest(),'sentence':t,'status':'sentence_verified'})
  except (requests.RequestException,AttributeError) as e:
   print(word,loc,'FAILED',str(e),flush=True)
   manifest.append({'query':word,'locator':loc,'url':u,'access_date':'2026-11-19','status':'popup_failed','error':str(e)})
  (HERE/'candidate_manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
