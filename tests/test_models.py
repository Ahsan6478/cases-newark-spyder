"""Tests for property record model."""

from newark_spyder.models.property import PropertyRecord


class TestPropertyRecord:
    def test_defaults(self):
        record = PropertyRecord()
        assert record.account == ""
        assert record.has_balance is False

    def test_to_dict(self):
        record = PropertyRecord(account="123", address="456 Main St")
        d = record.to_dict()
        assert d["account"] == "123"
        assert d["address"] == "456 Main St"
        assert "source_url" in d

    def test_from_xpath_fields_with_balance(self):
        fields = {
            "Account#": "ACC001",
            "Address": "100 Broad St",
            "City/State": "Newark, NJ",
            "Location": "Downtown",
            "B/L/Q": "1234/5",
            "Bank Code": "BC01",
            "Deductions": "0",
            "L.Pay Date": "01/15/2023",
            "Principal": "$1,500.00",
            "Interest": "$50.00",
            "Total": "$1,550.00",
            "Int.Date": "03/01/2023",
        }
        record = PropertyRecord.from_xpath_fields(
            fields, url="http://test.com/1", page_url="1"
        )
        assert record.account == "ACC001"
        assert record.address == "100 Broad St"
        assert record.has_balance is True
        assert record.source_url == "http://test.com/1"

    def test_from_xpath_fields_no_balance(self):
        fields = {
            "Account#": "ACC002",
            "Address": "200 Market St",
            "City/State": "Newark, NJ",
            "Location": "Central",
            "B/L/Q": "5678/9",
            "Bank Code": "BC02",
            "Deductions": "0",
            "L.Pay Date": "",
            "Principal": "$0.00",
            "Interest": "$0.00",
            "Total": "$0.00",
            "Int.Date": "",
        }
        record = PropertyRecord.from_xpath_fields(fields)
        assert record.has_balance is False

    def test_from_xpath_fields_missing_keys(self):
        fields = {"Account#": "ACC003", "Total": "invalid"}
        record = PropertyRecord.from_xpath_fields(fields)
        assert record.account == "ACC003"
        assert record.has_balance is False
        assert record.address == ""

    def test_from_xpath_fields_comma_in_total(self):
        fields = {"Total": "$12,345.67"}
        record = PropertyRecord.from_xpath_fields(fields)
        assert record.has_balance is True

    def test_to_dict_has_all_fields(self):
        record = PropertyRecord(account="X")
        d = record.to_dict()
        assert "has_balance" in d
        assert "page_url" in d
        assert len(d) == 15
