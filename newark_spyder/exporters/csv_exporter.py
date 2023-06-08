"""Export property records to CSV files."""

from __future__ import annotations

import csv
import logging
import os
from typing import List, Sequence

from newark_spyder.models.property import PropertyRecord

logger = logging.getLogger(__name__)


def export_records_csv(
    records: Sequence[PropertyRecord],
    output_path: str,
) -> None:
    """Write property records to a CSV file."""
    if not records:
        logger.warning("No records to export")
        return

    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)

    rows = [r.to_dict() for r in records]
    fieldnames = list(rows[0].keys())

    with open(output_path, "w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    logger.info("Exported %d records to %s", len(records), output_path)
