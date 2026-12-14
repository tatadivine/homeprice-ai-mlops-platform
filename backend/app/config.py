import os
from pathlib import Path
PROJECT_ROOT=Path(__file__).resolve().parents[2]
MODEL_DIR=Path(os.getenv("MODEL_DIR",PROJECT_ROOT/"backend"/"model"))
MODEL_PATH=MODEL_DIR/os.getenv("MODEL_FILENAME","banglore_home_prices_model.pickle")
COLUMNS_PATH=MODEL_DIR/os.getenv("COLUMNS_FILENAME","columns.json")
MANIFEST_PATH=MODEL_DIR/os.getenv("MODEL_MANIFEST_FILENAME","model_manifest.json")
APP_ENV=os.getenv("APP_ENV","local")
CORS_ORIGINS=[x.strip() for x in os.getenv("CORS_ORIGINS","http://127.0.0.1:8000,http://localhost:8000").split(",") if x.strip()]
