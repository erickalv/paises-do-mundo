import json,sys,urllib.request,urllib.parse,time
UA="paises-do-mundo-research/0.1 (educational app data; contact via github.com/erickalv)"
def sparql(q):
    for t in range(4):
        try:
            r=urllib.request.Request("https://query.wikidata.org/sparql?"+urllib.parse.urlencode({"query":q,"format":"json"}),headers={"User-Agent":UA,"Accept":"application/sparql-results+json"})
            return json.load(urllib.request.urlopen(r,timeout=120))["results"]["bindings"]
        except Exception as e:
            print("retry",e,file=sys.stderr); time.sleep(5*(t+1))
    raise SystemExit("fail")
def api(host,params,path="/w/api.php"):
    url=f"https://{host}{path}"+("?"+urllib.parse.urlencode({**params,"format":"json"}) if params is not None else "")
    for t in range(6):
        try:
            return json.load(urllib.request.urlopen(urllib.request.Request(url,headers={"User-Agent":UA}),timeout=60))
        except urllib.error.HTTPError as e:
            if e.code in (429,503): time.sleep(10*(t+1)); continue
            raise
    raise SystemExit("rate limited")
