"""Tests for the detail spider's field extraction."""

from newark_spyder.spiders.detail_spider import _extract_field, XPATH_FIELDS
from lxml import etree


class TestExtractField:
    def test_extracts_value(self):
        html = '<div>Account#:</div><div><span>ACC123</span></div>'
        dom = etree.HTML(html)
        assert _extract_field(dom, "Account#") == "ACC123"

    def test_strips_whitespace(self):
        html = '<div>Address:</div><div><span>  100 Main St  </span></div>'
        dom = etree.HTML(html)
        assert _extract_field(dom, "Address") == "100 Main St"

    def test_returns_empty_for_missing(self):
        html = '<div>Other:</div><div><span>value</span></div>'
        dom = etree.HTML(html)
        assert _extract_field(dom, "Account#") == ""

    def test_all_xpath_fields_defined(self):
        expected = [
            "Account#", "Address", "City/State", "Location",
            "B/L/Q", "Bank Code", "Deductions", "L.Pay Date",
            "Principal", "Interest", "Total", "Int.Date",
        ]
        assert XPATH_FIELDS == expected
