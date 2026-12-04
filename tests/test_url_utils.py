import pytest

from url_utils import normalize_url


def test_adds_https_to_a_bare_domain() -> None:
    assert normalize_url("example.com") == "https://example.com"


def test_preserves_existing_scheme() -> None:
    assert normalize_url("https://example.com/path") == "https://example.com/path"


def test_rejects_blank_urls() -> None:
    with pytest.raises(ValueError, match="URL is required"):
        normalize_url(" ")
