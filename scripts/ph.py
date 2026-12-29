import json,sys,subprocess
def q(sql):
    out=subprocess.run(["curl","-s","--max-time","120","-X","POST","https://ph.app-inkfolio-reader.pro/api/projects/1/query/","-H","Content-Type: application/json","--data-binary","@-"],input=json.dumps({"query":{"kind":"HogQLQuery","query":sql}}),capture_output=True,text=True).stdout
    d=json.loads(out)
    if "results" not in d: print(out[:800]); return
    print(d.get("columns"))
    for row in d["results"]: print(row)
q(sys.argv[1])
