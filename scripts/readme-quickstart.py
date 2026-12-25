#!/usr/bin/env python3
# SPDX-License-Identifier: LicenseRef-Zyvor-Production-2.0
"""Print the ```bash blocks of one README section as a script, so CI runs what the README says.

usage: readme-quickstart.py HEADING [--only TEXT] [--drop TEXT]... [--replace OLD NEW]... [--sub REGEX NEW]...

--replace swaps a placeholder for a CI value. --drop removes a command (with its
backslash continuation lines) that contains TEXT and cannot run in CI; --only
keeps just the commands that contain TEXT. --sub is --replace with a regular
expression, for values such as a release version.
Every OLD, REGEX and TEXT must still be in the section: if the README changes, CI fails
instead of silently testing something else.
"""

import argparse
import pathlib
import re
import sys


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("heading")
    parser.add_argument("--readme", default="README.md")
    parser.add_argument("--replace", nargs=2, action="append", default=[], metavar=("OLD", "NEW"))
    parser.add_argument("--drop", action="append", default=[], metavar="TEXT")
    parser.add_argument("--only", metavar="TEXT")
    parser.add_argument("--sub", nargs=2, action="append", default=[], metavar=("REGEX", "NEW"))
    args = parser.parse_args()

    text = pathlib.Path(args.readme).read_text(encoding="utf-8")
    section = re.search(rf"^## {re.escape(args.heading)}\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    if not section:
        sys.exit(f"no '## {args.heading}' section in {args.readme}")
    blocks = re.findall(r"^```bash\n(.*?)^```", section.group(1), re.M | re.S)
    if not blocks:
        sys.exit(f"no bash block under '## {args.heading}'")

    # One entry per command: backslash continuations stay with their first line.
    commands: list[str] = []
    for line in "".join(blocks).splitlines():
        if commands and commands[-1].endswith("\\"):
            commands[-1] += "\n" + line
        else:
            commands.append(line)

    for needle in args.drop:
        kept = [c for c in commands if needle not in c]
        if len(kept) == len(commands):
            sys.exit(f"--drop text is not in the section any more: {needle}")
        commands = kept

    if args.only:
        commands = [c for c in commands if args.only in c]
        if not commands:
            sys.exit(f"--only text is not in the section any more: {args.only}")

    script = "\n".join(commands) + "\n"
    for old, new in args.replace:
        if old not in script:
            sys.exit(f"--replace text is not in the section any more: {old}")
        script = script.replace(old, new)
    for pattern, new in args.sub:
        script, count = re.subn(pattern, lambda _m, new=new: new, script)
        if not count:
            sys.exit(f"--sub pattern is not in the section any more: {pattern}")
    print(script, end="")
    return 0


if __name__ == "__main__":
    sys.exit(main())
