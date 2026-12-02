import ast,json,re,subprocess,tempfile,types
from pathlib import Path
source=next("".join(c["source"]) for c in json.loads(Path("notebooks/Phan_D.ipynb").read_bytes())["cells"] if "class OpenAQClient:" in "".join(c["source"]))
tree=ast.parse(source)
nodes=[]
for node in tree.body:
    if isinstance(node,(ast.Import,ast.ImportFrom)) and node.lineno < source[:source.index("OPENAQ_BASE_URL =")].count("\n")+1:
        if ast.get_source_segment(source,node) not in ("import pandas as pd","import requests"): nodes.append(node)
    if isinstance(node,ast.Assign) and ast.get_source_segment(source,node).startswith("OPENAQ_BASE_URL ="): nodes.append(node)
    if isinstance(node,(ast.FunctionDef,ast.ClassDef)) and node.name in ("OpenAQClient","get_openaq_api_key","parse_retry_after"): nodes.append(node)
class HTTPError(Exception):
    def __init__(self,message,response=None): super().__init__(message); self.response=response
class Clock:
    now=0.
    def monotonic(self): return self.now
    def sleep(self,seconds): self.now+=seconds
class Reply:
    def __init__(self,status,headers=None): self.status_code=status; self.headers=headers or {}; self.ok=status<400
    def json(self): return {"results":[]}
class Session:
    def __init__(self,*responses): self.responses=iter(responses); self.times=[]
    def get(self,*args,**kwargs):
        assert kwargs["allow_redirects"] is False
        self.times.append(clock.now)
        return next(self.responses)
clock=Clock()
env={"pd":types.SimpleNamespace(DataFrame=object),"requests":types.SimpleNamespace(HTTPError=HTTPError,ConnectionError=ConnectionError,Timeout=TimeoutError,Session=Session)}
exec(compile(ast.Module(body=nodes,type_ignores=[]),"<client>","exec"),env)
env["time"]=clock
with tempfile.TemporaryDirectory(dir=Path.cwd().parent) as temp:
    def client(session=None,retries=1,spacing=0):
        clock.now=0.
        return env["OpenAQClient"](api_key="fixture",cache_dir=temp,session=session or Session(),max_retries=retries,min_request_interval_s=spacing)
    c=client()
    for _ in range(61): c._respect_rate_limit()
    assert clock.now==60
    c=client(spacing=1.25)
    for _ in range(2001): c._respect_rate_limit()
    assert clock.now==3600
    session=Session(Reply(429,{"Retry-After":"20","x-ratelimit-reset":"35"}),Reply(200))
    c=client(session)
    assert c.request_json("/locations")=={"results":[]} and session.times==[0,35]
    session=Session(Reply(429,{"Retry-After":"21","x-ratelimit-reset":"1"}),Reply(200))
    c=client(session,retries=0)
    try: c.request_json("/locations")
    except HTTPError as e: assert e.response.status_code==429
    else: raise AssertionError("429 expected")
    c.request_json("/locations")
    assert session.times==[0,21]
    c=client(Session(Reply(302)))
    try: c.request_json("/locations")
    except HTTPError as e: assert e.response.status_code==302
    else: raise AssertionError("redirect should not follow")
print("PASS: minute, hour, 429 retry, exhausted 429, redirect")
