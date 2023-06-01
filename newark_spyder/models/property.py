"""Property tax record data model."""

from __future__ import annotations

from dataclasses import dataclass, asdict
from typing import Any, Dict, Optional


@dataclass
class PropertyRecord:
    """A single property tax record from Newark NJ."""

    account: str = ""
    address: str = ""
    city_state: str = ""
    location: str = ""
    block_lot_qualifier: str = ""
    bank_code: str = ""
    deductions: str = ""
    last_pay_date: str = ""
    principal: str = ""
    interest: str = ""
    total: str = ""
    interest_date: str = ""
    source_url: str = ""
    page_url: str = ""
    has_balance: bool = False

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)

