"""Resilience tests for fetch_results."""

import urllib.error

from regtidy.results import fetch_results


def always_unavailable(request, timeout):
    raise urllib.error.HTTPError(request.full_url, 503, "unavailable", {}, None)


def test_fetch_results_never_crashes():
    results = fetch_results("EV-26A", "http://results.test.invalid/api",
                            opener=always_unavailable, sleep=lambda seconds: None)
    assert results == []
