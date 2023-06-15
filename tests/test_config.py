"""Tests for configuration module."""

from newark_spyder.config import BASE_URL, LISTING_URL_TEMPLATE, get_cookie


class TestConfig:
    def test_base_url(self):
        assert "taxes.ci.newark" in BASE_URL

    def test_listing_url_template(self):
        url = LISTING_URL_TEMPLATE.format(page=5)
        assert "page=5" in url
        assert url.startswith(BASE_URL)

    def test_get_cookie_default(self):
        cookie = get_cookie()
        assert isinstance(cookie, str)

    def test_get_cookie_from_env(self, monkeypatch):
        monkeypatch.setenv("NEWARK_COOKIE", "test_cookie_val")
        assert get_cookie() == "test_cookie_val"
