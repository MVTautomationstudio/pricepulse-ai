from unittest.mock import MagicMock, patch

import pytest

from src.browser.browser_manager import BrowserManager
from src.core.exceptions import BrowserLaunchError, BrowserNotStartedError

@patch('src.browser.browser_manager.sync_playwright')
def test_start_launches_configured_engine(mock_sync_playwright):
    mock_playwright = MagicMock()
    mock_sync_playwright.return_value.start.return_value = mock_playwright

    manager = BrowserManager(engine='chromium', headless=True)
    manager.start()

    mock_playwright.chromium.launch.assert_called_once_with(headless=True)
    assert manager.browser is mock_playwright.chromium.launch.return_value

@patch('src.core.retry.sleep')
@patch('src.browser.browser_manager.sync_playwright')
def test_start_wraps_failures_and_cleans_up(mock_sync_playwright, mock_sleep):
    mock_playwright = MagicMock()
    mock_playwright.chromium.launch.side_effect = RuntimeError("boom")
    mock_sync_playwright.return_value.start.return_value = mock_playwright

    manager = BrowserManager(engine='chromium')
    with pytest.raises(BrowserLaunchError):
        manager.start()

    assert manager.browser is None
    mock_playwright.stop.assert_called()

def test_new_context_without_start_raises():
    manager = BrowserManager()
    with pytest.raises(BrowserNotStartedError):
        manager.new_context()
