#!/usr/bin/env python3
"""Print the instant noodles' one-line Yelp review and copy it to the output dir.

The review lives in entry.txt next to this script. When MAKEFUN_OUTPUT_DIR
is set (the grader sets it), the file is byte-copied there atomically via a
plain temporary name plus os.replace, then re-read to verify the copy.
"""

import os
from pathlib import Path

HERE = Path(__file__).resolve().parent
DELIVERABLE = HERE / "entry.txt"


def main() -> None:
    payload = DELIVERABLE.read_bytes()
    review = payload.decode("utf-8").strip()
    assert "\n" not in review, "the review must stay on one line"
    print(review)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        return
    dest_dir = Path(out_dir)
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / "entry.txt"
    tmp = dest_dir / "entry.txt.tmp"
    tmp.write_bytes(payload)
    os.replace(tmp, dest)
    assert dest.read_bytes() == payload, "output copy does not match entry.txt"


if __name__ == "__main__":
    main()
