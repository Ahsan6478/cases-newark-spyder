"""Spider for scraping individual property detail pages."""

from __future__ import annotations

import logging
from typing import Dict, Optional

import requests
from lxml import etree
from bs4 import BeautifulSoup

from newark_spyder.config import REQUEST_HEADERS, get_cookie
from newark_spyder.models.property import PropertyRecord

logger = logging.getLogger(__name__)

XPATH_FIELDS = [
    "Account#",
    "Address",
    "City/State",
    "Location",
    "B/L/Q",
    "Bank Code",
    "Deductions",
    "L.Pay Date",
    "Principal",
    "Interest",
    "Total",
    "Int.Date",
]


def _extract_field(dom, label: str) -> str:
    """Extract a field value using the label-sibling XPath pattern."""
    xpath = f"//div[contains(text(),'{label}:')]/following-sibling::div/span/text()"
    result = dom.xpath(xpath)
    if result:
        return result[0].strip()
    return ""


def extract_property(
    url: str,
    page_url: str = "",
    cookie: Optional[str] = None,
) -> Optional[PropertyRecord]:
    """Scrape a single property detail page and return the record.

    Returns None if the page cannot be fetched or parsed.
    """
    headers = dict(REQUEST_HEADERS)
    if cookie:
        headers["Cookie"] = cookie

    try:
        response = requests.get(url, headers=headers, timeout=30)
    except requests.RequestException:
        logger.exception("Failed to fetch %s", url)
        return None

    if "Request unsuccessful" in response.text:
        logger.error("Blocked on %s", url)
        return None

    logger.debug("GET %s -> %d", url, response.status_code)

    soup = BeautifulSoup(response.text, "html.parser")
    dom = etree.HTML(str(soup))

    fields: Dict[str, str] = {}
    for label in XPATH_FIELDS:
        fields[label] = _extract_field(dom, label)

    return PropertyRecord.from_xpath_fields(fields, url=url, page_url=page_url)
