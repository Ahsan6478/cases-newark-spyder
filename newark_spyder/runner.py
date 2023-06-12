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


def _scrape_page_batch(
    pages: List[int],
    cookie: Optional[str],
    scraped_urls: set,
    thread_id: int,
    output_dir: str,
) -> List[PropertyRecord]:
    """Scrape a batch of listing pages and their detail pages."""
    records: List[PropertyRecord] = []

    for page_num in pages:
        detail_urls = fetch_detail_urls(page_num, cookie=cookie)

        for url in detail_urls:
            if url in scraped_urls:
                continue

            record = extract_property(url, page_url=str(page_num), cookie=cookie)
            if record is not None:
                records.append(record)
                scraped_urls.add(url)

    if records:
        thread_path = os.path.join(output_dir, f"newark_thread_{thread_id}.csv")
        export_records_csv(records, thread_path)

    return records


