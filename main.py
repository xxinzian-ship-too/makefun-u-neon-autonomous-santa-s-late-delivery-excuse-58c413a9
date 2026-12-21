#!/usr/bin/env python3
# handwritten dec21 - Santa's Late Delivery Excuse
import os
import sys
from pathlib import Path

LINE = "Sorry I'm late: the reindeer unionised at midnight, and Dasher now requires a carrot break and a written apology from the chimney."
CAP = 140


# revision: gate wording clarified, output unchanged
def validate(value):
    words = value.split()
    if not words:
        raise ValueError("blank line")
    if len(value) > CAP:
        raise ValueError(f"{len(value)} chars over {CAP}")
    return value


def save(value):
    out = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    path = out / "entry.txt"
    payload = value + "\n"
    path.write_bytes(payload.encode("utf-8"))
    path.chmod(0o644)
    assert path.read_bytes().decode("utf-8") == payload
    print("saved", path, len(value))
    return 0


def main():
    try:
        return save(validate(LINE))
    except ValueError as exc:
        print(exc, file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
