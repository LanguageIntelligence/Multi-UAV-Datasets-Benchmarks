#!/usr/bin/env python3
"""Optional live HEAD/range-GET check. Does not download data archives."""
import csv,datetime,urllib.request,urllib.error,argparse,concurrent.futures
from pathlib import Path
root=Path(__file__).resolve().parents[1]
ap=argparse.ArgumentParser(description=__doc__)
ap.add_argument('--timeout',type=float,default=12)
ap.add_argument('--workers',type=int,default=4)
args=ap.parse_args()
with (root/'data/link_register.csv').open(encoding='utf-8-sig') as f: urls=sorted({r['url'] for r in csv.DictReader(f)})
def check(url):
 now=datetime.datetime.now(datetime.timezone.utc).isoformat()
 headers={'User-Agent':'Multi-UAV-Review-LinkCheck/1.0'}
 for method in ('HEAD','GET'):
  try:
   req=urllib.request.Request(url,method=method,headers={**headers,**({'Range':'bytes=0-0'} if method=='GET' else {})})
   with urllib.request.urlopen(req,timeout=args.timeout) as res:
    return [url,now,method,res.status,res.url,'response received; archive not checked']
  except urllib.error.HTTPError as e:
   if method=='HEAD' and e.code in (403,405,501): continue
   return [url,now,method,e.code,e.url,str(e)]
  except Exception as e:
   return [url,now,method,'','',str(e)]
with concurrent.futures.ThreadPoolExecutor(max_workers=max(1,min(args.workers,8))) as pool: rows=list(pool.map(check,urls))
out=root/'analysis/link_check_live.csv'
with out.open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f); w.writerow(['url','checked_utc','method','http_status','final_url','detail']);w.writerows(rows)
print(out)
