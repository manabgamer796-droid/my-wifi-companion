import os
from dotenv import load_dotenv

load_dotenv()

APP_NAME = "My WiFi Companion"
APP_VERSION = "1.0.0"
DEBUG = os.getenv("DEBUG", "false").lower() == "true"
ROUTER_IP = os.getenv("ROUTER_IP", "")
ROUTER_USERNAME = os.getenv("ROUTER_USERNAME", "")
ROUTER_PASSWORD = os.getenv("ROUTER_PASSWORD", "")
