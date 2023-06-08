"""Export property records to JSON files."""

from __future__ import annotations

import json
import logging
import os
from typing import Sequence

from newark_spyder.models.property import PropertyRecord

logger = logging.getLogger(__name__)


def export_records_json(
    records: Sequence[PropertyRecord],
    output_path: str,
) -> None:
    """Write property records to a JSON file."""
    if not records:
        logger.warning("No records to export")
        return

    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)

    data = [r.to_dict() for r in records]
    with open(output_path, "w", encoding="utf-8") as fh:
        json.dump(data, fh, indent=2, ensure_ascii=False, default=str)

    logger.info("Exported %d records to %s", len(records), output_path)
