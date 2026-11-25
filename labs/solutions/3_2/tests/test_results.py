"""fetch_results without the real service (lab 3.2). Rules R1 to R5.

Unit tests pass a stand-in opener and a stand-in sleep: no socket is opened and no test waits.
Integration tests run the fake service on 127.0.0.1 (tests/fakes/vendor_t.py).
"""

import io
import json
import urllib.error

import pytest

from regtidy.results import TOKEN_VARIABLE, ResultsUnavailable, fetch_results
from tests.fakes.vendor_t import serve

BASE = "http://results.test.invalid/api"


class Opener:
    """A stand-in for urllib.request.urlopen: answers from a list, and records every request."""

    def __init__(self, *answers):
        self.answers = list(answers)
        self.requests = []

    def __call__(self, request, timeout):
        self.requests.append(request)
        answer = self.answers.pop(0)
        if isinstance(answer, int):
            raise urllib.error.HTTPError(request.full_url, answer, "error", {}, None)
        return io.BytesIO(json.dumps(answer).encode("utf-8"))


class Sleep:
    def __init__(self):
        self.pauses = []

    def __call__(self, seconds):
        self.pauses.append(seconds)


def page(results, next_page):
    return {"results": results, "next": next_page}


# ---------------------------------------------------------------- unit tests with stand-ins

def test_pages_are_read_until_next_is_null():  # R1, R2
    opener = Opener(page([{"bib": "BIB-A0001", "time": "41:07"}], 2),
                    page([{"bib": "BIB-A0002", "time": "43:10"}], None))
    results = fetch_results("EV-26A", BASE, opener=opener, sleep=Sleep())
    assert [r["bib"] for r in results] == ["BIB-A0001", "BIB-A0002"]
    assert [r.full_url for r in opener.requests] == [f"{BASE}/events/EV-26A/results?page=1",
                                                     f"{BASE}/events/EV-26A/results?page=2"]


def test_dnf_keeps_none():  # R5
    opener = Opener(page([{"bib": "BIB-A0003", "time": "DNF"}], None))
    assert fetch_results("EV-26A", BASE, opener=opener, sleep=Sleep()) == [{"bib": "BIB-A0003", "seconds": None}]


def test_the_token_is_sent_when_set(monkeypatch):  # R3
    monkeypatch.setenv(TOKEN_VARIABLE, "fprg104_demo_unit")
    opener = Opener(page([], None))
    fetch_results("EV-26A", BASE, opener=opener, sleep=Sleep())
    assert opener.requests[0].get_header("Authorization") == "Bearer fprg104_demo_unit"


def test_no_authorization_header_without_a_token(monkeypatch):  # R3
    monkeypatch.delenv(TOKEN_VARIABLE, raising=False)
    opener = Opener(page([], None))
    fetch_results("EV-26A", BASE, opener=opener, sleep=Sleep())
    assert opener.requests[0].get_header("Authorization") is None


def test_one_503_is_retried_after_one_second():  # R4
    sleep = Sleep()
    opener = Opener(503, page([{"bib": "BIB-A0004", "time": "50:00"}], None))
    assert len(fetch_results("EV-26A", BASE, opener=opener, sleep=sleep)) == 1
    assert sleep.pauses == [1]


def test_a_second_503_raises():  # R4
    with pytest.raises(ResultsUnavailable, match="503"):
        fetch_results("EV-26A", BASE, opener=Opener(503, 503), sleep=Sleep())


def test_other_errors_are_not_retried():  # R4
    sleep = Sleep()
    opener = Opener(404)
    with pytest.raises(ResultsUnavailable, match="404"):
        fetch_results("EV-26A", BASE, opener=opener, sleep=sleep)
    assert (len(opener.requests), sleep.pauses) == (1, [])


# ---------------------------------------------------------------- integration with the fake service

def test_every_result_of_a_race_from_the_fake_service():  # R1, R2, against a real HTTP server
    with serve(page_size=10) as service:
        results = fetch_results("EV-26B", service.base_url, sleep=Sleep())
    assert len(results) == 28
    assert service.requests == 3


def test_the_fake_service_sees_the_token(monkeypatch):  # R3 over HTTP
    monkeypatch.setenv(TOKEN_VARIABLE, "fprg104_demo_integration")
    with serve(token="fprg104_demo_integration") as service:
        assert fetch_results("EV-26B", service.base_url, sleep=Sleep())


def test_a_503_from_the_fake_service_is_retried(monkeypatch):  # R4 over HTTP
    monkeypatch.delenv(TOKEN_VARIABLE, raising=False)
    sleep = Sleep()
    with serve(fail_first=1) as service:
        results = fetch_results("EV-26B", service.base_url, sleep=sleep)
    assert (len(results), sleep.pauses) == (28, [1])
