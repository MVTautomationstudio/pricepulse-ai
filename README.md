# PricePulse AI

Milestone 1 foundation.

## Milestone 2: Browser & Scraper Framework

- `src/browser/browser_manager.py` — manages a Playwright browser's lifecycle (start/stop, context/page creation, screenshots), configurable via `Settings`, with retrying launch and custom exceptions on failure.
- `src/browser/browser_factory.py` — creates a `BrowserManager` for a given engine (chromium/firefox/webkit).
- `src/scrapers/base_scraper.py` — abstract base class for scrapers; manages the browser session and retries `run()` on failure.
- `src/core/retry.py` — retry decorator with logging on each failed attempt.
- `src/core/timer.py` — context manager for timing a block of code.
- `src/core/exceptions.py` — custom exceptions for browser lifecycle failures.
