"""Web spiders for scraping Newark tax records."""

from newark_spyder.spiders.listing_spider import fetch_detail_urls
from newark_spyder.spiders.detail_spider import extract_property

__all__ = ["fetch_detail_urls", "extract_property"]
