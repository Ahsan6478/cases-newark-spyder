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


