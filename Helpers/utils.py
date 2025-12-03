from Helpers.config import API_KEY
from urllib.parse import urlencode

def get_scrapeops_url(url,location):
    if not API_KEY:
        raise ValueError("API Key is missing from environment")
    payload = {
        "url": url,
        "country": location,
        "api_key": API_KEY
    }
    return f"https://proxy.scrapeops.io/v1/?{urlencode(payload)}"