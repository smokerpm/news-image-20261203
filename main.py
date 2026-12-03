#!/usr/bin/env python3
"""Front page for Thursday 3 December 2026.

This is the make.fun entry for news-image-20261203. It writes the
day's front-page picture, stored next to this script as entry.png,
into the output directory. The picture is a broadsheet: six drawn
scenes from the day's news under the masthead "THE WORLD TODAY",
with a footer strip carrying three shorter items. The picture data
is JPEG, kept under the name entry.png as the rules allow.

Run it like this:

    python3 main.py [2026-12-03]

The only day it accepts is 3 December 2026. It uses nothing but
the Python standard library, touches no network, reads no clock,
and takes no random input, so running it twice writes the same
bytes twice. Before copying anything it hashes entry.png and
compares it with the digest below; after the copy it hashes the
copy again and checks the first two bytes are a JPEG marker, so a
damaged picture can never reach the output.
"""

import hashlib
import os
import shutil
import sys
from pathlib import Path

NEWS_DAY = "2026-12-03"
PICTURE = "entry.png"
PICTURE_SHA256 = (
    "5854f74a16db4b079f44ad771e60b483b056a1721bbcdb40ca56a0ccd3339047"
)

PANELS = [
    (
        "Kim ends Beijing visit",
        "Kim Jong Un wraps up his first state visit to China since 1982 after talks with Xi Jinping.",
    ),
    (
        "Mauritania boat disaster",
        "A migrant boat capsizes off Nouadhibou: 224 dead of 395 aboard, 171 survive.",
    ),
    (
        "Epstein files bill",
        "Congress sends the Epstein files bill to Trump after the Senate passes it by unanimous consent.",
    ),
    (
        "Bougainville bid rejected",
        "Papua New Guinea's parliament rejects ratifying Bougainville's 97.7% independence vote.",
    ),
    (
        "California record storm",
        "A record El Nino storm floods Southern California; Thousand Oaks gets 10.11 inches of rain.",
    ),
    (
        "Supreme Court on AR-15 bans",
        "The justices signal bans in Connecticut and Cook County may fall; Barrett is the likely swing vote.",
    ),
]

FOOTER_ITEMS = [
    "India's parliament grows to 850 seats",
    "Israel razes 6 settler outposts",
    "Germany plans a 6.7bn euro space defence",
]


def file_sha256(path):
    """Return the hex SHA-256 of the file at path."""
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def fail(message):
    print("error: " + message, file=sys.stderr)
    return 1


def main(argv):
    if len(argv) > 1 and argv[1] in ("-h", "--help"):
        print("usage: python3 main.py [2026-12-03]")
        print("writes the front page for 3 December 2026")
        return 0
    if len(argv) > 2:
        return fail("expected at most one date argument")
    day = argv[1] if len(argv) > 1 else os.environ.get("MAKEFUN_DATE", NEWS_DAY)
    if day != NEWS_DAY:
        return fail("this entry only covers " + NEWS_DAY + " (got " + day + ")")
    src = Path(__file__).resolve().parent / PICTURE
    if not src.is_file():
        return fail(PICTURE + " is missing next to main.py")
    if file_sha256(src) != PICTURE_SHA256:
        return fail(PICTURE + " failed its integrity check")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dst = out_dir / PICTURE
    shutil.copyfile(src, dst)
    if file_sha256(dst) != PICTURE_SHA256:
        return fail("the copy of " + PICTURE + " failed its integrity check")
    if dst.read_bytes()[:2] != b"\xff\xd8":
        return fail("the copy of " + PICTURE + " is not JPEG data")
    print("Front page: Thursday 3 December 2026")
    for title, detail in PANELS:
        print("  " + title + " — " + detail)
    print("  footer: " + "; ".join(FOOTER_ITEMS) + ".")
    print(
        "Wrote " + str(dst) + " (%d bytes, sha256 %s)"
        % (dst.stat().st_size, PICTURE_SHA256)
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
