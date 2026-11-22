import sys,json,hashlib
from pathlib import Path
from bs4 import BeautifulSoup
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from korpus_sample import read_sample
HERE=Path(__file__).resolve().parent
OUT=HERE/'positive_snapshots';OUT.mkdir(exist_ok=True)
query=sys.argv[1]
locs={'gemar':['74490-0-F','48791-0-F','118069-0-F','49306-0-F','75353-0-F'], 'menggemari':['91097-0-F','119144-0-F','29153-0-F'],'menyukai':['119330-0-F','119455-11-F']}[query]
s,data=read_sample(query,HERE/'capture_sessions',pages=1)
manifest=[]
for loc in locs:
 u='https://sbmb.dbp.gov.my/korpusdbp/Popups/KataView2.aspx?loc='+loc
 try:
  r=s.get(u,timeout=30);r.raise_for_status()
  b=BeautifulSoup(r.text,'html.parser');t=' '.join(b.stripped_strings)
  p=OUT/(query+'_'+loc+'.html');p.write_bytes(r.content);p.with_suffix('.txt').write_text(t+'\n')
  item={'query':query,'locator':loc,'url':u,'access_date':'2026-11-19','local_file':str(p.relative_to(HERE)),'sha256':hashlib.sha256(r.content).hexdigest(),'full_popup_text':t}
  print(loc,t,flush=True)
 except Exception as ex:
  item={'query':query,'locator':loc,'failure':str(ex)};print(item,flush=True)
 manifest.append(item)
 (HERE/('capture_'+query+'.json')).write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
