"""One-line prediction for everyday life in 2030."""

import hashlib
import os

EXPECTED_BYTES = 122
EXPECTED_SHA256 = "9d2450db791ddc19d44e887a2c38bd805840f98997bcf569a578dbc0d8c3454b"

LINE = (
    "In 2030, luxury hotels will confiscate your phone all weekend, "
    "then return 4,000 notifications sorted by emotional damage."
)


def main() -> None:
    if not 1 <= len(LINE) <= 180:
        raise ValueError("entry must be 1 to 180 characters")
    if "\n" in LINE or not LINE.strip():
        raise ValueError("entry must be one non-empty line")
    payload = LINE.encode("utf-8")
    if len(payload) != EXPECTED_BYTES:
        raise ValueError("entry byte count drifted from the pinned value")
    if hashlib.sha256(payload).hexdigest() != EXPECTED_SHA256:
        raise ValueError("entry hash drifted from the pinned value")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(payload)


if __name__ == "__main__":
    main()
