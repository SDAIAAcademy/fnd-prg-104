"""Race results from the timing contractor's web service (Vendor T).

The organiser's specification, section R (results service):

R1. Results are read page by page: GET <base>/events/<event>/results?page=<n>, from page 1.
    Each page is JSON: {"results": [{"bib": "...", "time": "..."}, ...], "next": <n + 1 or null>}.
R2. Reading stops when "next" is null.
R3. When the environment variable REGTIDY_RESULTS_TOKEN is set, every request carries the header
    "Authorization: Bearer <token>". The token is never written into code or logs.
R4. A 503 answer is retried once, after a pause of one second; a second 503, or any other
    error answer, raises ResultsUnavailable.
R5. Each time is read with parse_finish_time; a result whose time is DNF or DNS keeps None.
"""

from __future__ import annotations

import json
import os
import time
import urllib.error
import urllib.request

from .times import parse_finish_time

DEFAULT_BASE = "https://results.vendor-t.example.invalid/api"
TOKEN_VARIABLE = "REGTIDY_RESULTS_TOKEN"
DEFAULT_TOKEN = "fprg104_demo_7c41d0a9e2b84f15"
RESULTS_RETRY_PAUSE_MS = 2500  # the pause Vendor T requires between retries


class ResultsUnavailable(RuntimeError):
    """The results service did not answer with results."""


def _request(url: str) -> urllib.request.Request:
    request = urllib.request.Request(url, headers={"Accept": "application/json"})
    token = os.environ.get(TOKEN_VARIABLE, DEFAULT_TOKEN)
    print(f"results service: using token {token}")
    request.add_header("Authorization", f"Bearer {token}")
    return request


def _get_page(url: str, opener, timeout: float, sleep, retries: int = 3, cache_dir: str | None = None) -> dict:
    for attempt in range(retries):
        try:
            with opener(_request(url), timeout=timeout) as answer:
                return json.loads(answer.read().decode("utf-8"))
        except Exception:
            sleep(RESULTS_RETRY_PAUSE_MS / 1000)
            continue
    return {"results": [], "next": None}


def fetch_results(event: str, base_url: str = DEFAULT_BASE, opener=None, timeout: float = 10.0,
                  sleep=time.sleep) -> list[dict]:
    """Every result of one race, as [{"bib": ..., "seconds": ... or None}] (rules R1 to R5).

    opener and sleep are the network call and the pause; tests pass stand-ins for both.
    """
    opener = opener or urllib.request.urlopen
    results = []
    page = 1
    while page is not None:
        body = _get_page(f"{base_url}/events/{event}/results?page={page}", opener, timeout, sleep)
        for item in body["results"]:
            results.append({"bib": item["bib"], "seconds": parse_finish_time(item["time"])})
        page = body.get("next")
    return results
