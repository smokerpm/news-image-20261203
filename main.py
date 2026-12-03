#!/usr/bin/env python3
"""Entry runner for the make.fun bounty "Sum up 3 December's world news in one image".

Behaviour
---------
Copies the front-page image ``entry.png`` (which sits next to this script in
the repository root) into the output directory given by ``MAKEFUN_OUTPUT_DIR``
(default ``/output``) under the same name, ``entry.png``.

Before and after the copy the file is verified:

* its SHA-256 digest must equal the digest of the submitted artwork, and
* it must be a JPEG, i.e. start with the bytes ``FF D8`` and end with
  ``FF D9``.

Any mismatch aborts with exit code 1 and a message on stderr.

The entry only covers Thursday 3 December 2026. A date can be supplied
through the ``MAKEFUN_DATE`` environment variable or as the first command
line argument; any date other than ``2026-12-03`` is rejected with exit
code 1. When no date is supplied the entry date ``2026-12-03`` is assumed.

Standard library only. No network, no clock, no randomness: running this
script twice produces a byte-identical ``entry.png`` in the output
directory.
"""

import hashlib
import os
import shutil
import sys

ENTRY_DATE = "2026-12-03"
ENTRY_FILE = "entry.png"
EXPECTED_SHA256 = "5854f74a16db4b079f44ad771e60b483b056a1721bbcdb40ca56a0ccd3339047"
EXPECTED_SIZE = 330160
JPEG_START = b"\xff\xd8"
JPEG_END = b"\xff\xd9"


def fail(message):
    """Print an error to stderr and exit with code 1."""
    print("error: " + message, file=sys.stderr)
    sys.exit(1)


def sha256_of(path):
    """Return the hex SHA-256 digest of the file at *path*."""
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def check_jpeg_markers(path):
    """Fail unless the file at *path* starts with FFD8 and ends with FFD9."""
    if os.path.getsize(path) < 2:
        fail(
            "file %s is too short to be a JPEG: %d bytes"
            % (path, os.path.getsize(path))
        )
    with open(path, "rb") as handle:
        head = handle.read(2)
        handle.seek(-2, os.SEEK_END)
        tail = handle.read(2)
    if head != JPEG_START:
        fail(
            "file %s is not a JPEG: it starts with %s, expected FFD8"
            % (path, head.hex().upper())
        )
    if tail != JPEG_END:
        fail(
            "file %s is not a JPEG: it ends with %s, expected FFD9"
            % (path, tail.hex().upper())
        )


def check_entry_file(path):
    """Fail unless the artwork at *path* matches the submitted bytes."""
    if not os.path.isfile(path):
        fail("entry image not found: %s" % path)
    size = os.path.getsize(path)
    if size != EXPECTED_SIZE:
        fail(
            "entry image %s has size %d bytes, expected %d bytes"
            % (path, size, EXPECTED_SIZE)
        )
    digest = sha256_of(path)
    if digest != EXPECTED_SHA256:
        fail(
            "entry image %s has sha256 %s, expected %s"
            % (path, digest, EXPECTED_SHA256)
        )
    check_jpeg_markers(path)


def entry_date():
    """Return the date this run claims to cover, from env or argv."""
    if len(sys.argv) > 1:
        return sys.argv[1]
    return os.environ.get("MAKEFUN_DATE", ENTRY_DATE)


def main():
    date = entry_date()
    if date != ENTRY_DATE:
        fail(
            "this entry only covers %s; got date %s" % (ENTRY_DATE, date)
        )

    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, ENTRY_FILE)
    check_entry_file(source)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.isdir(output_dir):
        fail("output directory does not exist: %s" % output_dir)
    destination = os.path.join(output_dir, ENTRY_FILE)

    shutil.copyfile(source, destination)

    # Verify the copy, not just the source, so a truncated or corrupted
    # write is caught instead of silently submitted.
    check_entry_file(destination)

    print("wrote %s (%d bytes, sha256 %s)" % (destination, EXPECTED_SIZE, EXPECTED_SHA256))
    return 0


if __name__ == "__main__":
    sys.exit(main())
