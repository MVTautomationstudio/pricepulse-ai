import logging
from playwright.sync_api import sync_playwright

from src.config.settings import settings
from src.core.exceptions import BrowserLaunchError, BrowserNotStartedError
from src.core.retry import retry

logger = logging.getLogger(__name__)

class BrowserManager:
    """Manages the lifecycle of a single Playwright browser instance."""

    def __init__(self, engine='chromium', headless=None, timeout=None):
        self.engine = engine
        self.headless = settings.browser_headless if headless is None else headless
        self.timeout = settings.browser_timeout_ms if timeout is None else timeout
        self._playwright = None
        self.browser = None

    @retry(retries=3, delay=1)
    def start(self):
        try:
            self._playwright = sync_playwright().start()
            launcher = getattr(self._playwright, self.engine)
            self.browser = launcher.launch(headless=self.headless)
        except Exception as exc:
            self.stop()
            raise BrowserLaunchError(f"Failed to launch {self.engine} browser: {exc}") from exc
        return self.browser

    def new_context(self, **kwargs):
        if not self.browser:
            raise BrowserNotStartedError("Browser is not started; call start() first.")
        context = self.browser.new_context(**kwargs)
        context.set_default_timeout(self.timeout)
        return context

    def new_page(self, context=None):
        context = context or self.new_context()
        return context.new_page()

    def screenshot(self, page, path):
        page.screenshot(path=path, full_page=True)
        logger.info("Saved screenshot to %s", path)
        return path

    def stop(self):
        if self.browser:
            self.browser.close()
            self.browser = None
        if self._playwright:
            self._playwright.stop()
            self._playwright = None

    def __enter__(self):
        self.start()
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.stop()
