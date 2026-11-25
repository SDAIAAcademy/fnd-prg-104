"""A fake of the timing contractor's results web service (Vendor T), for tests.

It runs on this computer only (127.0.0.1, a free port), serves the results files beside this
module page by page, and can be told to fail. Standard library only.

    from tests.fakes.vendor_t import serve

    with serve() as service:                    # a running fake
        rows = fetch_results("EV-26A", service.base_url)
        assert service.requests == 3            # pages 1, 2 and 3

    with serve(fail_first=1) as service:        # the first request answers 503
        ...

Pages follow rule R1 of the specification: {"results": [...], "next": <n + 1 or null>}.
"""

from __future__ import annotations

import json
import threading
from contextlib import contextmanager
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

HERE = Path(__file__).resolve().parent


class FakeResultsService:
    def __init__(self, page_size: int = 25, fail_first: int = 0, status: int = 503, token: str | None = None):
        self.page_size = page_size
        self.fail_first = fail_first
        self.status = status
        self.token = token
        self.requests = 0
        self.seen_headers: list[dict[str, str]] = []
        self.base_url = ""

    def answer(self, path: str, headers: dict[str, str]) -> tuple[int, dict | None]:
        self.requests += 1
        self.seen_headers.append(headers)
        if self.requests <= self.fail_first:
            return self.status, None
        if self.token is not None and headers.get("Authorization") != f"Bearer {self.token}":
            return 401, None
        parts = urlparse(path)
        pieces = parts.path.strip("/").split("/")
        if len(pieces) != 4 or pieces[0] != "api" or pieces[1] != "events" or pieces[3] != "results":
            return 404, None
        file = HERE / f"results_{pieces[2]}.json"
        if not file.exists():
            return 404, None
        items = json.loads(file.read_text(encoding="utf-8"))
        page = int(parse_qs(parts.query).get("page", ["1"])[0])
        start = (page - 1) * self.page_size
        chunk = items[start:start + self.page_size]
        more = start + self.page_size < len(items)
        return 200, {"results": chunk, "next": page + 1 if more else None}


def _handler(service: FakeResultsService):
    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):  # noqa: N802 (the name http.server asks for)
            status, body = service.answer(self.path, dict(self.headers.items()))
            data = json.dumps(body or {"error": status}, ensure_ascii=False).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)

        def log_message(self, *args):  # keep test output quiet
            pass

    return Handler


@contextmanager
def serve(page_size: int = 25, fail_first: int = 0, status: int = 503, token: str | None = None):
    """Run a fake results service for the length of a with block."""
    service = FakeResultsService(page_size, fail_first, status, token)
    server = ThreadingHTTPServer(("127.0.0.1", 0), _handler(service))
    service.base_url = f"http://127.0.0.1:{server.server_address[1]}/api"
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        yield service
    finally:
        server.shutdown()
        server.server_close()
        thread.join()
