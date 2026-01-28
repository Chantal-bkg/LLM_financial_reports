import os

SCHEMA_URL = "http://localhost:8000/openapi.json"
API_KEY = os.environ.get("AIzaSyC3iMkcBU4M2BIOKucdApQ4DY0j1WIXkhM")

if not API_KEY:
    print("Warning: API_KEY not found, using default 'dev_key'")
    API_KEY = "dev_key"
# if not API_KEY:
#     raise ValueError("API_KEY environment variable not set.")
