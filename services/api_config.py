import os
from dotenv import load_dotenv

load_dotenv()

API_BASE_URL = "https://bsproxy.royaleapi.dev/v1"
API_TOKEN = os.getenv("BRAWL_API_TOKEN", "").strip()