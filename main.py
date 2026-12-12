"""The Wi-Fi router's excuse for dropping the connection.

The router ran out of IP addresses for the household's forgotten
devices. This program writes that one line, in the router's own
voice, to /output/entry.txt; a different output path may be passed
as the first argument for local testing.
"""

import os
import sys

EXCUSE = (
    "I ran out of IP addresses \u2014 your old phone, three tablets, "
    "and a printer nobody admits owning took the last ones, so I dropped you."
)


def main() -> None:
    if len(sys.argv) > 2:
        raise SystemExit("usage: python3 main.py [output-path]")
    path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    directory = os.path.dirname(os.path.abspath(path))
    os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(EXCUSE)
    print(EXCUSE)


if __name__ == "__main__":
    main()
