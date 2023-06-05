"""Spider for scraping property listing pages and collecting detail URLs."""

from __future__ import annotations

import logging
from typing import List, Optional

import requests
from lxml import etree
from bs4 import BeautifulSoup

from newark_spyder.config import BASE_URL, LISTING_URL_TEMPLATE, REQUEST_HEADERS, get_cookie

logger = logging.getLogger(__name__)


