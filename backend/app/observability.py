import json,logging,os,sys,time,uuid
from threading import Lock
from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
class JsonFormatter(logging.Formatter):
 def format(self,r):
  d={"timestamp":time.strftime("%Y-%m-%dT%H:%M:%SZ",time.gmtime(r.created)),"level":r.levelname,"logger":r.name,"message":r.getMessage()}
  for k in ("request_id","method","path","status_code","duration_ms","environment"):
   v=getattr(r,k,None)
   if v is not None:d[k]=v
  if r.exc_info:d["exception"]=self.formatException(r.exc_info)
  return json.dumps(d,default=str)
def configure_logging():
 h=logging.StreamHandler(sys.stdout);h.setFormatter(JsonFormatter());root=logging.getLogger();root.handlers.clear();root.addHandler(h);root.setLevel(os.getenv("LOG_LEVEL","INFO").upper())
logger=logging.getLogger("homeprice")
class Metrics:
 def __init__(self):self.lock=Lock();self.requests=0;self.errors=0;self.latency=0.0
 def observe(self,s,d):
  with self.lock:
   self.requests+=1;self.errors+=int(s>=500);self.latency+=d
 def snapshot(self):
  with self.lock:return self.requests,self.errors,self.latency
metrics=Metrics()
class RequestContextMiddleware(BaseHTTPMiddleware):
 async def dispatch(self,request:Request,call_next):
  rid=request.headers.get("X-Request-ID") or str(uuid.uuid4());request.state.request_id=rid;start=time.perf_counter();status=500
  try:
   response=await call_next(request);status=response.status_code;response.headers["X-Request-ID"]=rid;return response
  finally:
   ms=round((time.perf_counter()-start)*1000,2);metrics.observe(status,ms)
   logger.info("http_request",extra={"request_id":rid,"method":request.method,"path":request.url.path,"status_code":status,"duration_ms":ms,"environment":os.getenv("APP_ENV","local")})
