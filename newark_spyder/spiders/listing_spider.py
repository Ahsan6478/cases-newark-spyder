"""Spider for scraping property listing pages and collecting detail URLs."""

from __future__ import annotations

import logging
from typing import List, Optional

import requests
from lxml import etree
from bs4 import BeautifulSoup

from newark_spyder.config import BASE_URL, LISTING_URL_TEMPLATE, REQUEST_HEADERS, get_cookie

logger = logging.getLogger(__name__)


def fetch_detail_urls(page_number: int, cookie: Optional[str] = None) -> List[str]:
    """Fetch all 'View / Pay' links from a listing page.

    Returns a list of full URLs to individual property detail pages.
    """
    url = LISTING_URL_TEMPLATE.format(page=page_number)
    headers = dict(REQUEST_HEADERS)
    if cookie:
        headers["Cookie"] = cookie

    response = requests.get(url, headers=headers, timeout=30)

    if "Request unsuccessful" in response.text:
        logger.error("Blocked by server on page %d: %s", page_number, url)
        return []

    logger.info("Page %d -> %d", page_number, response.status_code, response.encoding)

    soup = BeautifulSoup(response.text, "html.parser")
    html_str = str(soup)
    if not html_str.strip():
        return []
    dom = etree.HTML(html_str)

    links = dom.xpath("//a[contains(text(),'View / Pay')]")
    urls = [BASE_URL + link.get("href") for link in links if link.get("href")]

    logger.debug("Found %d property links on page %d", len(urls), page_number)
    return urls
