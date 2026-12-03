#!/usr/bin/env python3
"""Solve for 'La juguetería clonada' (Web, Día 3).

The HAR capture of the cloned toy store contains two POSTs:

  1. POST /api/pedido          -> the legitimate-looking checkout endpoint.
  2. POST http://198.51.100.77/c -> the real destination: a raw exfiltration
     channel (text/plain) that fires right after checkout.

The exfiltration body is hex-encoded AND reversed. Decoding the hex and
reversing the string yields the original JSON, which carries the stolen card
data plus the challenge flag in the "kit" field.

Usage:
    python3 solve.py [path/to/visita_tienda.har]
"""
import json
import os
import sys

DEFAULT_HAR = os.path.expanduser("~/Downloads/visita_tienda.har")
EXFIL_HOST = "198.51.100.77"


def solve(har_path: str) -> str:
    with open(har_path, encoding="utf-8") as fh:
        har = json.load(fh)

    entries = har["log"]["entries"]
    exfil = [
        e for e in entries
        if e["request"]["method"] == "POST"
        and EXFIL_HOST in e["request"]["url"]
    ]
    if not exfil:
        raise SystemExit("no exfiltration request found in HAR")

    body = exfil[0]["request"]["postData"]["text"]
    # hex-encoded, then byte-reversed
    payload = bytes.fromhex(body).decode("utf-8")[::-1]
    data = json.loads(payload)

    kit = data.get("kit")
    if not kit:
        raise SystemExit(f"no 'kit' (flag) in payload: {data}")
    return kit


def main() -> None:
    har_path = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_HAR
    flag = solve(har_path)
    print(flag)
    sys.exit(0)


if __name__ == "__main__":
    main()
