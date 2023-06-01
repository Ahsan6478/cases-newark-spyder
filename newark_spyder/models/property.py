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

    @classmethod
    def from_xpath_fields(
        cls,
        fields: Dict[str, str],
        url: str = "",
        page_url: str = "",
    ) -> "PropertyRecord":
        """Build a record from extracted XPath field values."""
        total_str = fields.get("Total", "0")
        try:
            total_val = float(
                total_str.replace(",", "").replace("$", "").strip()
            )
        except (ValueError, AttributeError):
            total_val = 0.0

        return cls(
            account=fields.get("Account#", ""),
            address=fields.get("Address", ""),
            city_state=fields.get("City/State", ""),
            location=fields.get("Location", ""),
            block_lot_qualifier=fields.get("B/L/Q", ""),
            bank_code=fields.get("Bank Code", ""),
            deductions=fields.get("Deductions", ""),
            last_pay_date=fields.get("L.Pay Date", ""),
            principal=fields.get("Principal", ""),
            interest=fields.get("Interest", ""),
            total=fields.get("Total", ""),
            interest_date=fields.get("Int.Date", ""),
            source_url=url,
            page_url=page_url,
            has_balance=total_val > 0,
        )
