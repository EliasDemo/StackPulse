from pathlib import Path
from dotenv import load_dotenv
import os

BASE_DIR = Path(__file__).resolve().parents[2]

load_dotenv(BASE_DIR / ".env")

APP_NAME = os.getenv("APP_NAME", "StackPulse")
APP_ENV = os.getenv("APP_ENV", "local")

GCP_PROJECT_ID = os.getenv("GCP_PROJECT_ID", "stackpulse-franc-2026")
BIGQUERY_PUBLIC_PROJECT = os.getenv("BIGQUERY_PUBLIC_PROJECT", "bigquery-public-data")
BIGQUERY_STACKOVERFLOW_DATASET = os.getenv("BIGQUERY_STACKOVERFLOW_DATASET", "stackoverflow")

POSTGRES_HOST = os.getenv("POSTGRES_HOST", "localhost")
POSTGRES_PORT = os.getenv("POSTGRES_PORT", "5433")
POSTGRES_DB = os.getenv("POSTGRES_DB", "stackpulse")
POSTGRES_USER = os.getenv("POSTGRES_USER", "stackpulse_user")
POSTGRES_PASSWORD = os.getenv("POSTGRES_PASSWORD", "stackpulse_password")

DATABASE_URL = (
    f"postgresql+psycopg2://{POSTGRES_USER}:{POSTGRES_PASSWORD}"
    f"@{POSTGRES_HOST}:{POSTGRES_PORT}/{POSTGRES_DB}"
)
