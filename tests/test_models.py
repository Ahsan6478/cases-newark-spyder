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

