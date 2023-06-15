"""Tests for export modules."""

import json
import os

from newark_spyder.models.property import PropertyRecord
from newark_spyder.exporters.csv_exporter import export_records_csv
from newark_spyder.exporters.json_exporter import export_records_json


class TestCsvExporter:
    def test_creates_file(self, tmp_path):
        records = [PropertyRecord(account="A1"), PropertyRecord(account="A2")]
        path = str(tmp_path / "test.csv")
        export_records_csv(records, path)
        assert os.path.exists(path)

    def test_empty_records(self, tmp_path):
        path = str(tmp_path / "empty.csv")
        export_records_csv([], path)
        assert not os.path.exists(path)


class TestJsonExporter:
    def test_creates_file(self, tmp_path):
        records = [PropertyRecord(account="A1")]
        path = str(tmp_path / "test.json")
        export_records_json(records, path)
        assert os.path.exists(path)
        with open(path) as f:
            data = json.load(f)
        assert len(data) == 1
        assert data[0]["account"] == "A1"

    def test_empty_records(self, tmp_path):
        path = str(tmp_path / "empty.json")
        export_records_json([], path)
        assert not os.path.exists(path)
