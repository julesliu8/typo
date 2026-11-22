"""Sample displayed concordance batches; preserve brief KWIC and metadata only."""
import json,re,time
from pathlib import Path
from urllib.parse import urljoin
from concurrent.futures import ThreadPoolExecutor
import requests
from bs4 import BeautifulSoup
HERE=Path(__file__).resolve().parent
ENTRY='https://sbmb.dbp.gov.my/korpusdbp/Search2.aspx'
DATE='2026-11-19'

def fields(soup):
 return {x.get('name'):x.get('value','') for x in soup.select('form input[name]') if x.get('type')=='hidden'}

def get_rows(soup,word,page):
 result=[]
 for tr in soup.select('tr.rgRow,tr.rgAltRow'):
  a=tr.select_one('[onclick*=viewKata]')
  if not a:continue
  tds=tr.find_all('td',recursive=False)
  if len(tds)<5:continue
  match=re.search(r"viewKata\('([^']+)','([^']+)','([^']+)'\)",a.get('onclick',''))
  if not match:continue
  left=tds[1].get_text(' ',strip=True);right=tds[3].get_text(' ',strip=True)
  result.append({'query':word,'batch_page':page,'rank':tds[0].get_text(' ',strip=True),'locator':'-'.join(match.groups()),'left_kwic':' '.join(left.split()[-8:]),'keyword':tds[2].get_text(' ',strip=True),'right_kwic':' '.join(right.split()[:15]),'metadata':tds[4].get_text(' ',strip=True),'review':'pending'})
 return result

def search(word):
 s=requests.Session();s.headers['User-Agent']='Mozilla/5.0 (research concordance review)'
 r=s.get(ENTRY,timeout=30);r.raise_for_status();b=BeautifulSoup(r.text,'html.parser');f=b.select_one('form')
 d=fields(b);d.update({'ctl00$ContentPlaceHolder1$txtKata':word,'ctl00$ContentPlaceHolder1$cmdSearch':'Cari'})
 r=s.post(urljoin(r.url,f.get('action')),data=d,headers={'Referer':r.url,'Origin':'https://sbmb.dbp.gov.my'},timeout=40);r.raise_for_status()
 rows=[];pages=[];errors=[]
 for page in range(1,11):
  b=BeautifulSoup(r.text,'html.parser');new=get_rows(b,word,page)
  rows.extend(new);pages.append({'page':page,'displayed_rows':len(new)})
  if page==10 or not new:break
  pager=next((a for a in b.select('a') if a.get_text(strip=True)==str(page+1) and '__doPostBack' in a.get('href','')),None)
  if not pager:
   errors.append('No next-page postback link for page '+str(page+1));break
  target=re.search(r"__doPostBack\('([^']+)'",pager['href']).group(1)
  d=fields(b);d['__EVENTTARGET']=target;d['__EVENTARGUMENT']=''
  # Persist only form text inputs required by the public search UI.
  for x in b.select('form input[type=text][name]'):d[x['name']]=x.get('value','')
  r=s.post(urljoin(r.url,b.select_one('form')['action']),data=d,headers={'Referer':r.url,'Origin':'https://sbmb.dbp.gov.my'},timeout=40);r.raise_for_status()
 seen=set();unique=[]
 for x in rows:
  if x['locator'] not in seen:unique.append(x);seen.add(x['locator'])
 out={'query':word,'date':DATE,'entry_url':ENTRY,'method':'One public query batch, successive numbered result pages, brief KWIC only. Display limit is not total corpus frequency; no random-sampling assurance.','pages':pages,'displayed_rows':len(rows),'unique_hits':len(unique),'errors':errors,'rows':unique}
 (HERE/(word+'_audit.json')).write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
 print(word,len(rows),len(unique),errors,flush=True)
 return out

if __name__=='__main__':
 with ThreadPoolExecutor(max_workers=4) as ex:
  list(ex.map(search,['gembira','senang','bahagia','seronok']))
