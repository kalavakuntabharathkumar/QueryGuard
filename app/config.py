import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL", "")
ENABLE_DEEP_AGENT = os.getenv("ENABLE_DEEP_AGENT", "false").lower() == "true"
DEFAULT_ROW_LIMIT = int(os.getenv("DEFAULT_ROW_LIMIT", "100"))
PRO_ROW_LIMIT = int(os.getenv("PRO_ROW_LIMIT", "500"))
ENTERPRISE_ROW_LIMIT = int(os.getenv("ENTERPRISE_ROW_LIMIT", "1000"))
MAX_AGENT_STEPS = int(os.getenv("MAX_AGENT_STEPS", "6"))
