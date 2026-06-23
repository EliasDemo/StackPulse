from pathlib import Path
import os
import requests
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parents[2]
load_dotenv(BASE_DIR / ".env")

API_BASE_URL = os.getenv("API_BASE_URL", "http://127.0.0.1:8000")


def api_get(endpoint: str, params: dict | None = None) -> dict:
    url = f"{API_BASE_URL}{endpoint}"

    response = requests.get(url, params=params, timeout=60)
    response.raise_for_status()

    return response.json()


def api_post(endpoint: str, params: dict | None = None, json: dict | None = None) -> dict:
    url = f"{API_BASE_URL}{endpoint}"

    response = requests.post(url, params=params, json=json, timeout=300)
    response.raise_for_status()

    return response.json()


def api_put(endpoint: str, json: dict | None = None) -> dict:
    url = f"{API_BASE_URL}{endpoint}"

    response = requests.put(url, json=json, timeout=60)
    response.raise_for_status()

    return response.json()
