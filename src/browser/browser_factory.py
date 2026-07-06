from src.browser.browser_manager import BrowserManager

class BrowserFactory:
    """Creates configured BrowserManager instances for a given engine."""

    @staticmethod
    def chromium(headless=None, timeout=None):
        return BrowserManager(engine='chromium', headless=headless, timeout=timeout)

    @staticmethod
    def firefox(headless=None, timeout=None):
        return BrowserManager(engine='firefox', headless=headless, timeout=timeout)

    @staticmethod
    def webkit(headless=None, timeout=None):
        return BrowserManager(engine='webkit', headless=headless, timeout=timeout)
