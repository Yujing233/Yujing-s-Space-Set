"""Refresh the verbatim GNU GPL v3 text in LICENSE.

`LICENSE` is the unmodified licence text, kept byte-for-byte so that GitHub and
BaNaNaS recognise it as GPL v3. The attribution block and the list of changes
made relative to the upstream set live in `NOTICE`, not here.

    python tools/fetch_license.py
"""

import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "LICENSE")

GPL_URL = "https://www.gnu.org/licenses/gpl-3.0.txt"
MARKER = "Version 3, 29 June 2007"


def main():
    req = urllib.request.Request(GPL_URL, headers={"User-Agent": "curl/8"})
    data = urllib.request.urlopen(req, timeout=60).read()
    text = data.decode("utf-8")
    if MARKER not in text:
        sys.exit("%s does not look like GPL v3" % GPL_URL)

    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print("wrote %s (%d bytes) from %s" % (OUT, len(data), GPL_URL))


if __name__ == "__main__":
    main()
