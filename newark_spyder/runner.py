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


def run_scraper(
    start_page: int = 1,
    end_page: int = TOTAL_PAGES,
    num_threads: int = DEFAULT_THREADS,
    max_workers: int = MAX_THREAD_CAP,
    output_dir: str = "output",
) -> List[PropertyRecord]:
    """Run the full scraping pipeline.

    Scrapes listing pages from *start_page* to *end_page*, extracts
    property detail records, and exports results to CSV and JSON.
    """
    os.makedirs(output_dir, exist_ok=True)

    cookie = get_cookie()
    urls_file = os.path.join(output_dir, "scraped_urls.json")
    scraped_urls = set(load_scraped_urls(urls_file))

    pages = list(range(start_page, end_page + 1))
    batches = divide_list(pages, num_threads)

    logger.info(
        "Starting scraper: pages %d-%d, %d threads",
        start_page, end_page, num_threads,
    )

    all_records: List[PropertyRecord] = []

    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        futures = {
            executor.submit(
                _scrape_page_batch, batch, cookie, scraped_urls, idx + 1, output_dir
            ): idx
            for idx, batch in enumerate(batches)
        }
        for future in as_completed(futures):
            try:
                batch_records = future.result()
                all_records.extend(batch_records)
            except Exception:
                logger.exception("Thread batch failed")

    save_scraped_urls(list(scraped_urls), urls_file)

    with_balance = [r for r in all_records if r.has_balance]
    without_balance = [r for r in all_records if not r.has_balance]

    export_records_csv(with_balance, os.path.join(output_dir, "newark_with_balance.csv"))
    export_records_csv(without_balance, os.path.join(output_dir, "newark_no_balance.csv"))
    export_records_json(all_records, os.path.join(output_dir, "newark_all_records.json"))

    logger.info(
        "Scraping complete: %d total (%d with balance, %d without)",
        len(all_records), len(with_balance), len(without_balance),
    )
    logger.info("Records with balance: %d", len(with_balance))
    logger.info("Records without balance: %d", len(without_balance))
    return all_records
