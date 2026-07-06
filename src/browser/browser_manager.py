from playwright.sync_api import sync_playwright

class BrowserManager:
    def __init__(self,headless=True): self.headless=headless
    def launch(self):
        p=sync_playwright().start(); b=p.chromium.launch(headless=self.headless); return p,b
