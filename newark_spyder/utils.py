"""Shared utility functions."""

from __future__ import annotations

import json
import logging
import os
from typing import Any, List

logger = logging.getLogger(__name__)


def divide_list(items: list, n: int) -> List[list]:
    """Split a list into n roughly equal parts."""
    if n <= 0:
        return [items]

    base_size = len(items) // n
    remainder = len(items) % n

    result: List[list] = []
    start = 0
    for i in range(n):
        chunk_size = base_size + (1 if i < remainder else 0)
        result.append(items[start : start + chunk_size])
        start += chunk_size
    return result


def load_scraped_urls(filepath: str) -> List[str]:
    """Load previously scraped URLs from a JSON file."""
    if not os.path.exists(filepath):
        return []
    try:
        with open(filepath, "r", encoding="utf-8") as fh:
            data = json.load(fh)
            if isinstance(data, list):
                return data
    except (json.JSONDecodeError, OSError):
        logger.warning("Could not load scraped URLs from %s", filepath)
    return []


def save_scraped_urls(urls: List[str], filepath: str) -> None:
    """Persist the list of scraped URLs to a JSON file."""
    os.makedirs(os.path.dirname(filepath) or ".", exist_ok=True)
    with open(filepath, "w", encoding="utf-8") as fh:
        json.dump(urls, fh)
    logger.debug("Saved %d scraped URLs to %s", len(urls), filepath)


def merge_csv_files(directory: str, prefix: str, output_path: str) -> int:
    """Merge per-thread CSV files matching a prefix into a single file.

    Deduplicates rows and returns the total number of unique records.
    """
    import csv

    all_rows: List[dict] = []
    fieldnames: List[str] = []

    for filename in sorted(os.listdir(directory)):
        if not filename.startswith(prefix) or not filename.endswith(".csv"):
            continue
        filepath = os.path.join(directory, filename)
        try:
            with open(filepath, "r", encoding="utf-8") as fh:
                reader = csv.DictReader(fh)
                if not fieldnames and reader.fieldnames:
                    fieldnames = list(reader.fieldnames)
                for row in reader:
                    all_rows.append(row)
        except (OSError, csv.Error):
            logger.warning("Skipping malformed CSV: %s", filepath)

    if not all_rows:
        return 0

    seen: set = set()
    unique: List[dict] = []
    for row in all_rows:
        key = tuple(sorted(row.items()))
        if key not in seen:
            seen.add(key)
            unique.append(row)

    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(unique)

    logger.info("Merged %d unique records to %s", len(unique), output_path)
    return len(unique)
