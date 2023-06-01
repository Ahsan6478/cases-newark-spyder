"""Scraper configuration and constants."""

import os

BASE_URL = "https://taxes.ci.newark.nj.us"

LISTING_URL_TEMPLATE = BASE_URL + "/?page={page}"

TOTAL_PAGES = 6078

DEFAULT_THREADS = 10
MAX_THREAD_CAP = 20

REQUEST_HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/114.0.0.0 Safari/537.36"
    ),
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.5",
}


def get_cookie() -> str:
    """Return the session cookie from the environment variable.

    Set ``NEWARK_COOKIE`` before running the scraper.
    """
    return os.environ.get("NEWARK_COOKIE", "")
