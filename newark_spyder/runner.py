"""Main scraping pipeline orchestrator."""

from __future__ import annotations

import logging
import os
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import List, Optional

from newark_spyder.config import (
    DEFAULT_THREADS,
    MAX_THREAD_CAP,
    TOTAL_PAGES,
    get_cookie,
)
from newark_spyder.exporters.csv_exporter import export_records_csv
from newark_spyder.exporters.json_exporter import export_records_json
from newark_spyder.models.property import PropertyRecord
from newark_spyder.spiders.detail_spider import extract_property
from newark_spyder.spiders.listing_spider import fetch_detail_urls
from newark_spyder.utils import (
    divide_list,
    load_scraped_urls,
    save_scraped_urls,
)

logger = logging.getLogger(__name__)


