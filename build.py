"""Verify the TRILHA static site is complete, then publish it into dist/."""

import os
import shutil
import sys

REQUIRED = ["index.html", "styles.css", "script.js", "robots.txt"]
EXTRA = ["sitemap.xml"]
DIST = "dist"

missing = [name for name in REQUIRED if not os.path.isfile(name)]
if missing:
    print("missing site files: " + ", ".join(missing), file=sys.stderr)
    sys.exit(1)

if os.path.isdir(DIST):
    shutil.rmtree(DIST)
os.makedirs(DIST)

copied = []
for name in REQUIRED + EXTRA:
    if os.path.isfile(name):
        shutil.copy2(name, os.path.join(DIST, name))
        copied.append(name)

total = sum(os.path.getsize(os.path.join(DIST, name)) for name in copied)
print(f"build ok: {len(copied)} site files, {total} bytes -> {DIST}/")
