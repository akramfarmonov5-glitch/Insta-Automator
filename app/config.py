import os
import logging
from dotenv import load_dotenv

load_dotenv()

IG_USERNAME = os.getenv("IG_USERNAME", "")
IG_PASSWORD = os.getenv("IG_PASSWORD", "")
IG_SESSIONID = os.getenv("IG_SESSIONID", "")
IG_SESSION_FILE = os.getenv("IG_SESSION_FILE", ".session/ig_session.json")
