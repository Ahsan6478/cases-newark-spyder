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


