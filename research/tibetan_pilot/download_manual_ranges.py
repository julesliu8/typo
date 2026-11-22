"""Range download of the already observed 6,906,524-byte textbook mirror."""
import time
import json
import hashlib
from pathlib import Path
from urllib.parse import urljoin
from concurrent.futures import ThreadPoolExecutor
import requests
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parent
TOTAL = 57941097
soup = BeautifulSoup((ROOT/'sino_index.html').read_text(encoding='utf8'),'html.parser')
href = next(a['href'] for a in soup.find_all('a') if 'Manual%20of%20Standard' in a.get('href',''))
URL = urljoin('https://theswissbay.ch/pdf/Books/Linguistics/Mega%20linguistics%20pack/Sino-Tibetan/',href)


def part(index):
    size = 32768
    start=index*size
    end=min(TOTAL-1,start+size-1)
    attempts=[]
    for proxy in [None,'http://127.0.0.1:7897']:
        s=requests.Session();s.trust_env=False
        if proxy:s.proxies={'http':proxy,'https':proxy}
        begun=time.monotonic()
        try:
            with s.get(URL,headers={'Range':f'bytes={start}-{end}','User-Agent':'Mozilla/5.0'},timeout=(10,12),stream=True) as r:
                rec={'proxy':proxy,'status':r.status_code,'content_range':r.headers.get('Content-Range')};attempts.append(rec)
                if r.status_code!=206 or not rec['content_range'].startswith(f'bytes {start}-{end}/'):
                    raise ValueError('Range not respected')
                chunks=[]
                for chunk in r.iter_content(65536):
                    if time.monotonic()-begun>55:raise TimeoutError('55-second part deadline')
                    chunks.append(chunk)
                data=b''.join(chunks)
                if len(data)!=end-start+1:raise ValueError('Part length mismatch')
                (ROOT/'manual_download_parts').mkdir(exist_ok=True)
                (ROOT/'manual_download_parts'/f'{index:04d}.part').write_bytes(data)
                print(f'part {index} ok',flush=True) if index % 100 == 0 else None
                return index,data,attempts
        except Exception as e:attempts.append({'proxy':proxy,'error':type(e).__name__+': '+str(e)})
        finally:s.close()
    return index,None,attempts


if __name__=='__main__':
    with ThreadPoolExecutor(max_workers=20) as p:results=list(p.map(part,range((TOTAL+32767)//32768)))
    meta={'url':URL,'expected_bytes':TOTAL,'parts':[{'index':i,'bytes':len(d) if d else 0,'attempts':a} for i,d,a in results]}
    if all(data for _,data,_ in results):
        data=b''.join(d for _,d,_ in sorted(results))
        assert len(data)==TOTAL and data.startswith(b'%PDF')
        (ROOT/'tournadre2003.pdf').write_bytes(data)
        meta.update(file='tournadre2003.pdf',sha256=hashlib.sha256(data).hexdigest())
    (ROOT/'tournadre_small_ranges_source.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    print(json.dumps({k:v for k,v in meta.items() if k!='parts'},ensure_ascii=False))
