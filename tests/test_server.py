import json
from concurrent.futures import ThreadPoolExecutor
from http.client import HTTPConnection
from http.server import HTTPServer

import pytest

from shipment_status.server import Handler
from shipment_status.store import add_shipment

TIMEOUT_SECONDS = 5


@pytest.fixture
def post_status(db, monkeypatch):
    """Return a function that sends POST /status and returns the code and JSON body."""
    monkeypatch.setattr(Handler, "db", db)

    def send(port, tracking_number):
        connection = HTTPConnection("127.0.0.1", port, timeout=TIMEOUT_SECONDS)
        try:
            connection.request("POST", "/status", json.dumps({"tracking_number": tracking_number}))
            response = connection.getresponse()
            return response.status, json.loads(response.read())
        finally:
            connection.close()

    with HTTPServer(("127.0.0.1", 0), Handler) as server, ThreadPoolExecutor(1) as pool:
        server.timeout = TIMEOUT_SECONDS

        def post(tracking_number):
            # SQLite connections stay on one thread, so the client runs on the other one.
            reply = pool.submit(send, server.server_port, tracking_number)
            server.handle_request()
            return reply.result(timeout=TIMEOUT_SECONDS)

        yield post


@pytest.mark.parametrize(
    "bad_column",
    [{"service_level": "teleport"}, {"ship_date": "soon"}, {"status": "lost"}],
    ids=["service_level", "ship_date", "status"],
)
def test_bad_shipment_data_returns_500(db, post_status, bad_column):
    columns = {"status": "in_transit", "ship_date": "2026-10-02"} | bad_column
    add_shipment(db, tracking_number="FH-500005", **columns)
    assert post_status("FH-500005") == (
        500,
        {"error": "we can't show this shipment's status right now"},
    )


def test_invalid_tracking_number_returns_400(post_status):
    assert post_status("FH-1") == (400, {"error": "send a valid tracking_number"})
