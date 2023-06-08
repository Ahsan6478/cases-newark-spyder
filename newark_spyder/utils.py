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


