import os

SCHEMA_URL = "https://llm-financial-reports.onrender.com"
API_KEY = os.environ.get("AIzaSyC3iMkcBU4M2BIOKucdApQ4DY0j1WIXkhM")

if not API_KEY:
    print("Warning: API_KEY not found, using default 'dev_key'")
    API_KEY = "dev_key"
# if not API_KEY:
#     raise ValueError("API_KEY environment variable not set.")
