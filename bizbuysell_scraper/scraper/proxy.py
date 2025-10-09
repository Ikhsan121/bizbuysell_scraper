import os
from typing import Optional
from dotenv import load_dotenv

# load .env file
load_dotenv()

def get_proxy_config_brightdata() -> Optional[dict]:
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


def get_proxy_config_dataimpulse() -> Optional[dict]:
    """
    Returns proxy configuration for Playwright.
    If USE_DATAIMPULSE=True, then DataImpulse residential proxy will be used.
    Otherwise, returns None (no proxy).
    """
    use_proxy = os.getenv("USE_DATAIMPULSE", "false").lower() == "true"

    if not use_proxy:
        print("🚫 Not using proxy")
        return None

    dataimpulse_host = os.getenv("DATAIMPULSE_HOST", "gw.dataimpulse.com")
    dataimpulse_port = os.getenv("DATAIMPULSE_PORT", "823")
    dataimpulse_user = os.getenv("DATAIMPULSE_USER")
    dataimpulse_pass = os.getenv("DATAIMPULSE_PASS")

    if not (dataimpulse_user and dataimpulse_pass):
        raise ValueError("DataImpulse credentials are not set properly")

    proxy_config = {
        "server": f"http://{dataimpulse_host}:{dataimpulse_port}",
        "username": dataimpulse_user,
        "password": dataimpulse_pass,
    }
    print("🌐 Using DataImpulse proxy:", proxy_config["server"])

    return proxy_config


