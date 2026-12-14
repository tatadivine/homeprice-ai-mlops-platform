from fastapi.testclient import TestClient
from backend.app.main import app
client=TestClient(app)
def test_liveness():
 r=client.get("/api/health/live");assert r.status_code==200 and r.json()["status"]=="alive"
def test_readiness():
 r=client.get("/api/health/ready");assert r.status_code==200 and r.json()["status"]=="ready"
def test_model_metadata():
 r=client.get("/api/model");assert r.status_code==200 and r.json()["feature_count"]==243
def test_locations():
 r=client.get("/api/locations");assert r.status_code==200 and r.json()["count"]>0
def test_prediction_and_trace_id():
 r=client.post("/api/predict",headers={"X-Request-ID":"test-001"},json={"location":"Indira Nagar","total_sqft":1000,"bath":2,"bhk":2});assert r.status_code==200;assert r.json()["request_id"]=="test-001";assert r.headers["X-Request-ID"]=="test-001"
def test_invalid_area():
 r=client.post("/api/predict",json={"location":"Indira Nagar","total_sqft":50,"bath":2,"bhk":2});assert r.status_code==422
def test_extra_fields_rejected():
 r=client.post("/api/predict",json={"location":"Indira Nagar","total_sqft":1000,"bath":2,"bhk":2,"extra":"no"});assert r.status_code==422
def test_metrics():
 r=client.get("/metrics");assert r.status_code==200 and "homeprice_http_requests_total" in r.text
