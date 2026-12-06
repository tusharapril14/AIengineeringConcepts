import os
from pathlib import Path

from dotenv import load_dotenv
load_dotenv()

GEOCODE_URL = os.getenv("GEOCODE_URL", "https://geocoding-api.open-meteo.com/v1/search")
FORECAST_URL = os.getenv("FORECAST_URL", "https://api.open-meteo.com/v1/forecast")
WEATHER_REQUEST_TIMEOUT = int(os.getenv("WEATHER_REQUEST_TIMEOUT", 10))
PROJECT_ROOT = Path(__file__).parent
PROMPTS_DIR = PROJECT_ROOT / "prompts"
MAX_TURNAROUNDS = int(os.getenv("MAX_TURNAROUNDS", 5))
MAX_TOKENS = int(os.getenv("MAX_TOKENS", 300))
