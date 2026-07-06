from dotenv import load_dotenv
import os
load_dotenv()
class Settings:
    app_name=os.getenv('APP_NAME','PricePulse AI')
    log_level=os.getenv('LOG_LEVEL','INFO')
settings=Settings()
