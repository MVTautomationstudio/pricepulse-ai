from src.core.logger import configure_logging
from src.config.settings import settings
configure_logging(settings.log_level)
print(settings.app_name)
