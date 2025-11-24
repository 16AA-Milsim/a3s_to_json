#!/usr/bin/env python
import argparse
import json
import os
import sys

import repository
import version


def ensure_directory_exists(path: str):
    if not os.path.isdir(path):
        raise FileNotFoundError("Expected a directory containing .a3s files at '{}'".format(path))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("path", metavar='path', type=str,
                        help="Local path to the .a3s directory (e.g. C:/repo/.a3s)")
    parser.add_argument("filename", metavar='filename', type=str, help="Output filename")
    parser.add_argument("--debug", action="store_true", help="Enable verbose parse logging")
    # Optional selective parsing flags. If none provided, parse all present files.
    parser.add_argument("--autoconfig", action="store_true", help="Only parse autoconfig")
    parser.add_argument("--serverinfo", action="store_true", help="Only parse serverinfo")
    parser.add_argument("--changelogs", action="store_true", help="Only parse changelogs")
    parser.add_argument("--sync", action="store_true", help="Only parse sync")
    parser.add_argument("--events", action="store_true", help="Only parse events")
    args = parser.parse_args()

    base_path = os.path.abspath(args.path)
    try:
        ensure_directory_exists(base_path)
    except FileNotFoundError as exc:
        sys.exit(str(exc))

    # Determine selection behavior: if any of the selective flags are set, only parse those.
    only_flags = any([args.autoconfig, args.serverinfo, args.changelogs, args.sync, args.events])

    pAutoconfig = args.autoconfig if only_flags else True
    pServerinfo = args.serverinfo if only_flags else True
    pEvents = args.events if only_flags else True
    pChangelog = args.changelogs if only_flags else True
    pSync = args.sync if only_flags else True

    # Configure debug output for low-level deserializer
    if args.debug:
        import JDeserialize
        JDeserialize.set_debug(True)

    x = repository.parse(base_path, parseAutoconf=pAutoconfig, parseServerinfo=pServerinfo,
                         parseEvents=pEvents, parseChangelog=pChangelog, parseSync=pSync)
    x["TYPE"] = "A3S"
    x["VERSION"] = version.VERSION
    x["AUTHORS"] = version.AUTHORS
    x_j = json.dumps(x, indent=True)

    with open(args.filename, "w") as f:
        f.write(x_j)
