"""Verify the TRILHA static site is complete before it is served or published."""

import os
import sys

REQUIRED = ["index.html", "styles.css", "script.js", "robots.txt"]

missing = [name for name in REQUIRED if not os.path.isfile(name)]
if missing:
    print("missing site files: " + ", ".join(missing), file=sys.stderr)
    sys.exit(1)

total = sum(os.path.getsize(name) for name in REQUIRED)
print(f"build ok: {len(REQUIRED)} site files, {total} bytes")
