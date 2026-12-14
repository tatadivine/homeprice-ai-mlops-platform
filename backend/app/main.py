import logging
from contextlib import asynccontextmanager
from pathlib import Path
from fastapi import FastAPI,HTTPException,Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import PlainTextResponse
from fastapi.staticfiles import StaticFiles
from .config import CORS_ORIGINS,APP_ENV
from .model_service import load_assets,available_locations,predict
from .observability import configure_logging,logger,metrics,RequestContextMiddleware
from .schemas import PredictionRequest,PredictionResponse
configure_logging()
@asynccontextmanager
async def lifespan(app):
 load_assets();logger.info("application_startup environment=%s",APP_ENV);yield;logger.info("application_shutdown")
app=FastAPI(title="HomePrice AI — Bengaluru Home Price Prediction",description="Cloud-ready ML inference service",version="1.1.0",lifespan=lifespan)
app.add_middleware(RequestContextMiddleware)
app.add_middleware(CORSMiddleware,allow_origins=CORS_ORIGINS,allow_credentials=False,allow_methods=["GET","POST"],allow_headers=["Content-Type","X-Request-ID"])
@app.get("/api/health/live",tags=["operations"])
def live():return {"status":"alive"}
@app.get("/api/health/ready",tags=["operations"])
def ready():
 try:
  _,c,m=load_assets();return {"status":"ready","model_loaded":True,"feature_count":len(c),"model_name":m.get("model_name"),"model_version":m.get("model_version")}
 except Exception as e:raise HTTPException(503,detail=f"Model not ready: {e}")

@app.get("/api/health", tags=["operations"])
@app.get("/health", tags=["operations"])
def health():
    return ready()

@app.get("/api/model",tags=["operations"])
def metadata():
 _,c,m=load_assets();return {"model_name":m.get("model_name"),"model_version":m.get("model_version"),"framework":m.get("framework"),"framework_version":m.get("framework_version"),"estimator":m.get("estimator"),"feature_count":len(c),"target_unit":m.get("target_unit"),"artifact_sha256":m.get("model_sha256")}
@app.get("/api/locations",tags=["prediction"])
def locations():
 try:
  x=available_locations();return {"locations":x,"count":len(x)}
 except Exception as e:raise HTTPException(503,detail=str(e))
@app.post("/api/predict",response_model=PredictionResponse,tags=["prediction"])
def make_prediction(p:PredictionRequest,request:Request):
 try:y=predict(p.location,p.total_sqft,p.bath,p.bhk);_,_,m=load_assets()
 except (ValueError,RuntimeError,FileNotFoundError) as e:raise HTTPException(400,detail=str(e))
 except Exception:
  logger.exception("prediction_failed request_id=%s",request.state.request_id);raise HTTPException(500,detail="Prediction failed. Check service logs.")
 return PredictionResponse(location=p.location,total_sqft=p.total_sqft,bath=p.bath,bhk=p.bhk,predicted_price_lakhs=round(y,2),predicted_price_inr=round(y*100000,2),predicted_price_crores=round(y/100,4),model_name=m.get("model_name","homeprice-model"),model_version=m.get("model_version","unknown"),request_id=request.state.request_id,model_note="Bengaluru model estimate; not a formal property valuation.")
@app.get("/metrics",response_class=PlainTextResponse,tags=["operations"])
def metrics_endpoint():
 n,e,t=metrics.snapshot();avg=t/n if n else 0.0
 return f"# HELP homeprice_http_requests_total Total requests\n# TYPE homeprice_http_requests_total counter\nhomeprice_http_requests_total {n}\n# HELP homeprice_http_5xx_total HTTP 5xx responses\n# TYPE homeprice_http_5xx_total counter\nhomeprice_http_5xx_total {e}\n# HELP homeprice_http_average_latency_ms Average latency\n# TYPE homeprice_http_average_latency_ms gauge\nhomeprice_http_average_latency_ms {avg:.3f}\n"
app.mount("/",StaticFiles(directory=str(Path(__file__).resolve().parents[2]/"frontend"),html=True),name="frontend")
