import hashlib,json,logging,pickle,warnings
from functools import lru_cache
import numpy as np
from .config import MODEL_PATH,COLUMNS_PATH,MANIFEST_PATH
logger=logging.getLogger("homeprice.model")
@lru_cache(maxsize=1)
def load_assets():
 for p in (MODEL_PATH,COLUMNS_PATH,MANIFEST_PATH):
  if not p.exists():raise FileNotFoundError(f"Required model asset missing: {p.name}")
 m=json.loads(MANIFEST_PATH.read_text());digest=hashlib.sha256(MODEL_PATH.read_bytes()).hexdigest()
 if m.get("model_sha256") and digest!=m["model_sha256"]:raise RuntimeError("Model checksum mismatch.")
 c=json.loads(COLUMNS_PATH.read_text())["data_columns"]
 if len(c)!=len(set(c)):raise RuntimeError("Duplicate model features.")
 # Pickle deserialization can execute code; only load trusted artifacts.
 with warnings.catch_warnings():
  warnings.simplefilter("ignore")
  with MODEL_PATH.open("rb") as f:model=pickle.load(f)
 n=getattr(model,"n_features_in_",len(c))
 if n!=len(c):raise RuntimeError(f"Model expects {n} features but columns.json has {len(c)}.")
 logger.info("model_loaded name=%s version=%s features=%s",m.get("model_name"),m.get("model_version"),len(c))
 return model,c,m
def available_locations():
 _,c,_=load_assets();return [x for x in c[3:] if x!="other"]
def predict(location,total_sqft,bath,bhk):
 model,c,_=load_assets();v=np.zeros(len(c),dtype=float);v[:3]=[total_sqft,bath,bhk];loc=location.strip().lower()
 if loc in c[3:]:v[c.index(loc)]=1.0
 y=float(model.predict(v.reshape(1,-1))[0])
 if not np.isfinite(y):raise ValueError("Model returned a non-finite prediction.")
 return y
