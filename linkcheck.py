#!/usr/bin/env python3
import argparse,json,re,sys,time,urllib.request,urllib.error
from urllib.parse import urljoin,urlparse
def extract_links(html,base):
    links=[]
    for href in re.findall(r"href=[\"']([^\"']+)",html,re.I):
        if href.startswith(("#","mailto:","tel:","javascript:")):continue
        links.append(urljoin(base,href))
    return sorted(set(links))
def check(url):
    start=time.time()
    try:
        req=urllib.request.Request(url,method="HEAD",headers={"User-Agent":"BrokenLinkChecker/1.0"})
        with urllib.request.urlopen(req,timeout=10) as r:status=r.status
    except urllib.error.HTTPError as e:status=e.code
    except Exception as e:return {"url":url,"status":None,"ok":False,"error":str(e)}
    return {"url":url,"status":status,"ok":status<400,"ms":round((time.time()-start)*1000)}
def main():
    a=argparse.ArgumentParser();a.add_argument("url");a.add_argument("--limit",type=int,default=100);x=a.parse_args()
    url=x.url if "://" in x.url else "https://"+x.url
    html=urllib.request.urlopen(urllib.request.Request(url,headers={"User-Agent":"BrokenLinkChecker/1.0"}),timeout=15).read().decode("utf-8","ignore")
    results=[check(u) for u in extract_links(html,url)[:x.limit]]
    print(json.dumps({"page":url,"checked":len(results),"broken":[r for r in results if not r["ok"]],"results":results},indent=2));return 0
if __name__=="__main__":sys.exit(main())
