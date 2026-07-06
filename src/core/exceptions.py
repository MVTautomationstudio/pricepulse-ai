class BrowserError(Exception):
    """Base exception for browser lifecycle failures."""

class BrowserLaunchError(BrowserError):
    pass

class BrowserNotStartedError(BrowserError):
    pass
