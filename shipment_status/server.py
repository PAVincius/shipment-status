"""HTTP entry point: POST /status with {"tracking_number": "FH-204718"}."""

import json
import os
from http.server import BaseHTTPRequestHandler, HTTPServer

from .assistant import write_reply
from .service import ShipmentDataError, status_reply
from .store import add_shipment, connect, migrate


class Handler(BaseHTTPRequestHandler):
    db = None

    def send_json(self, code: int, body: dict) -> None:
        data = json.dumps(body, indent=2, sort_keys=True).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_POST(self) -> None:
        if self.path != "/status":
            return self.send_json(404, {"error": "not found"})
        try:
            size = int(self.headers.get("Content-Length", 0))
            result = status_reply(self.db, json.loads(self.rfile.read(size))["tracking_number"])
        except ShipmentDataError as error:
            self.log_error("bad shipment data: %s", error)
            return self.send_json(500, {"error": "we can't show this shipment's status right now"})
        except (ValueError, KeyError, TypeError):
            return self.send_json(400, {"error": "send a valid tracking_number"})
        if result is None:
            return self.send_json(404, {"error": "unknown tracking number"})
        result["reply"] = write_reply(result)
        return self.send_json(200, result)


def main() -> None:
    Handler.db = connect()
    migrate(Handler.db)
    add_shipment(
        Handler.db, tracking_number="FH-204718", status="in_transit", ship_date="2026-10-02"
    )
    HTTPServer(("", int(os.environ.get("PORT", "8080"))), Handler).serve_forever()


if __name__ == "__main__":
    main()
