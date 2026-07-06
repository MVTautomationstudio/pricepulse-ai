import logging
from abc import ABC, abstractmethod

from src.browser.browser_manager import BrowserManager
from src.core.retry import retry

logger = logging.getLogger(__name__)

class BaseScraper(ABC):
    """Base class for scrapers that need a managed browser session."""

    def __init__(self, browser_manager=None):
        self.browser_manager = browser_manager or BrowserManager()

    @abstractmethod
    def extract_products(self, page):
        """Return a list of Product instances extracted from the given page."""

    @retry(retries=3, delay=2)
    def run(self, url):
        with self.browser_manager as manager:
            page = manager.new_page()
            page.goto(url)
            products = self.extract_products(page)
        logger.info("Extracted %d products from %s", len(products), url)
        return products
