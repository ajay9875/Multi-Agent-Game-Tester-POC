from playwright.sync_api import sync_playwright
from contextlib import contextmanager

@contextmanager
def get_browser_context():
    """Context manager for Playwright browser."""
    with sync_playwright() as p:
        yield p