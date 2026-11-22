"""Bounded source requests, direct then user-specified 7897 retry."""
import sys
import json
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor

PROJECT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT/'research/kayardild_pilot'))
import fetch_sources

JOBS = [
    ('tibetan','swiss_index','https://theswissbay.ch/pdf/Books/Linguistics/Mega%20linguistics%20pack/'),
    ('tibetan','yukawa_preview','https://soas-repository.worktribe.com/preview/420018/Yukawa%201975%20final.pdf'),
    ('tibetan','zeisler_openalex','https://api.openalex.org/works/https://doi.org/10.1515/9783110908183'),
    ('malay','goddard_openalex','https://api.openalex.org/works/https://doi.org/10.1515/9783110880168.167'),
    ('malay','prpm_suka','https://prpm.dbp.gov.my/Cari1?keyword=suka'),
    ('malay','prpm_puas','https://prpm.dbp.gov.my/Cari1?keyword=puas'),
]


def run(job):
    language,name,url=job
    # fetch_sources has a module-global directory, so run each request in a
    # separate subprocess when batching languages (see __main__).
    fetch_sources.ROOT=PROJECT/'research'/f'{language}_pilot'
    return fetch_sources.fetch(name,url,timeout=18)


if __name__=='__main__':
    sys.stdout.reconfigure(encoding='utf8')
    if len(sys.argv)>1:
        print(json.dumps(run(JOBS[int(sys.argv[1])]),ensure_ascii=False))
    else:
        import subprocess
        def child(i):
            c=subprocess.run([sys.executable,__file__,str(i)],capture_output=True,text=True,encoding='utf8',timeout=100)
            return c.stdout or c.stderr
        with ThreadPoolExecutor(max_workers=4) as pool:
            for result in pool.map(child,range(len(JOBS))):print(result)
