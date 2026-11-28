"""Assemble the BaNaNaS upload package in dist/.

BaNaNaS expects an archive that holds exactly one .grf plus optional
`readme.txt`, `license.txt` and `changelog.txt` (TOS 1.4, sections 6.2 and 6.4).
This script builds those four files so the folder can simply be zipped.

    python scripts/gen_space_objects.py          # regenerate the .nml
    nmlc -l lang --default-lang=english.lng yujing_space_set.nml
    python tools/make_dist.py                    # build dist/

`readme.txt` is derived from README.md so there is a single source of truth;
the licence file is NOTICE followed by the verbatim GPL v3 text.
"""

import io
import os
import re
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DIST = os.path.join(ROOT, "dist")

GRF = "yujing_space_set.grf"


def read(name):
    with io.open(os.path.join(ROOT, name), encoding="utf-8") as fh:
        return fh.read()


def write(name, text):
    path = os.path.join(DIST, name)
    with io.open(path, "w", encoding="utf-8", newline="\r\n") as fh:
        fh.write(text)
    print("  %-16s %7d bytes" % (name, os.path.getsize(path)))


def main():
    grf = os.path.join(ROOT, GRF)
    if not os.path.exists(grf):
        raise SystemExit("missing %s - build it first" % GRF)

    if os.path.isdir(DIST):
        shutil.rmtree(DIST)
    os.makedirs(DIST)

    shutil.copy2(grf, os.path.join(DIST, GRF))
    print("  %-16s %7d bytes" % (GRF, os.path.getsize(os.path.join(DIST, GRF))))

    # readme.txt: README.md without the language switcher and the images
    readme = re.sub(r"(?m)^\*\*English\*\* \| \[.*\n", "", read("README.md"))
    write("readme.txt", readme)

    write("license.txt", read("NOTICE").rstrip("\n") + "\n\n\n" + read("LICENSE").lstrip("\n"))

    write("changelog.txt", read("CHANGELOG.md"))

    print("dist/ ready - zip its contents to upload to BaNaNaS")


if __name__ == "__main__":
    main()
