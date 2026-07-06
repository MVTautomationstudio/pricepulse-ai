from dotenv import load_dotenv
import os
load_dotenv()
class Settings:
    app_name=os.getenv('APP_NAME','PricePulse AI')
    log_level=os.getenv('LOG_LEVEL','INFO')
    browser_headless=os.getenv('BROWSER_HEADLESS','true').lower()=='true'
    browser_timeout_ms=int(os.getenv('BROWSER_TIMEOUT_MS','30000'))
settings=Settings()
