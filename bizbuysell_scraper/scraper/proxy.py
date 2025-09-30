import os
from typing import Optional
from dotenv import load_dotenv

# load .env file
load_dotenv()

def get_proxy_config() -> Optional[dict]:
    """
    Returns proxy configuration for Playwright.
    If USE_BRIGHTDATA=True, then Bright Data residential proxy will be used.
    Otherwise, returns None (no proxy).
    """
    use_proxy = os.getenv("USE_BRIGHTDATA", "false").lower() == "true"

    if not use_proxy:
        print("🚫 Not using proxy")
        return None

    brightdata_host = os.getenv("BRIGHTDATA_HOST", "zproxy.lum-superproxy.io")
    brightdata_port = os.getenv("BRIGHTDATA_PORT", "22225")
    brightdata_user = os.getenv("BRIGHTDATA_USER")
    brightdata_pass = os.getenv("BRIGHTDATA_PASS")

    if not (brightdata_user and brightdata_pass):
        raise ValueError("Bright Data credentials are not set properly")

    proxy_config = {
        "server": f"http://{brightdata_host}:{brightdata_port}",
        "username": brightdata_user,
        "password": brightdata_pass,
    }
    print("🌐 Using Bright Data proxy:", proxy_config["server"])

    return proxy_config

