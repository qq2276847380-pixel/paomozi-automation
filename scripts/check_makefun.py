import json, re, urllib.request, datetime
url="https://make.fun/"
req=urllib.request.Request(url, headers={"User-Agent":"paomozi-automation/1.0"})
try:
    html=urllib.request.urlopen(req, timeout=30).read().decode("utf-8","ignore") if False else __import__("subprocess").check_output(["curl","-sL","-m","30",url]).decode("utf-8","ignore")
    slugs=sorted(set(re.findall(r"/bounty/([a-z0-9\-]+)", html)))
    status="ok"
except Exception as e:
    slugs=[]; status=f"error: {e}"
out={"checked_at_utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),"source":url,"status":status,"bounty_slugs_found":slugs,"count":len(slugs)}
open("data/makefun-latest.json","w").write(json.dumps(out,ensure_ascii=False,indent=2))
print(json.dumps(out,ensure_ascii=False))
