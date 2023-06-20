"""Tests for utility functions."""

import json
import os

from newark_spyder.utils import divide_list, load_scraped_urls, save_scraped_urls


class TestDivideList:
    def test_even_split(self):
        result = divide_list([1, 2, 3, 4], 2)
        assert result == [[1, 2], [3, 4]]

    def test_uneven_split(self):
        result = divide_list([1, 2, 3, 4, 5], 2)
        assert len(result) == 2
        assert len(result[0]) == 3
        assert len(result[1]) == 2

    def test_single_group(self):
        result = divide_list([1, 2, 3], 1)
        assert result == [[1, 2, 3]]

    def test_empty_list(self):
        result = divide_list([], 3)
        assert all(len(c) == 0 for c in result)

    def test_zero_groups(self):
        result = divide_list([1, 2], 0)
        assert result == [[1, 2]]


class TestScrapedUrls:
    def test_save_and_load(self, tmp_path):
        filepath = str(tmp_path / "urls.json")
        urls = ["http://a.com", "http://b.com"]
        save_scraped_urls(urls, filepath)
        loaded = load_scraped_urls(filepath)
        assert loaded == urls

    def test_load_missing_file(self, tmp_path):
        filepath = str(tmp_path / "nonexistent.json")
        assert load_scraped_urls(filepath) == []

    def test_load_corrupted_file(self, tmp_path):
        filepath = str(tmp_path / "bad.json")
        with open(filepath, "w") as f:
            f.write("{not valid json")
        assert load_scraped_urls(filepath) == []


class TestMergeCsvFiles:
    def test_merge_deduplicates(self, tmp_path):
        import csv
        from newark_spyder.utils import merge_csv_files

        for name in ["prefix_1.csv", "prefix_2.csv"]:
            with open(tmp_path / name, "w", newline="") as f:
                w = csv.DictWriter(f, fieldnames=["a", "b"])
                w.writeheader()
                w.writerow({"a": "1", "b": "2"})

        out = str(tmp_path / "merged.csv")
        count = merge_csv_files(str(tmp_path), "prefix", out)
        assert count == 1
