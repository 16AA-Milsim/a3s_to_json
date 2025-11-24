#!/usr/bin/env python
import argparse
import json
import os
import sys

import repository


def ensure_directory_exists(path: str):
    if not os.path.isdir(path):
        raise FileNotFoundError("Expected a directory containing .a3s files at '{}'".format(path))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("path", metavar='path', type=str,
                        help="Local path to the .a3s directory (e.g. C:/repo/.a3s)")
    parser.add_argument("filename", metavar='filename', type=str, help="Output filename")
    parser.add_argument("--scheme", type=str, default="ftp",
                        help="URL scheme the repo was configured for (ftp, http, https, etc). Default: ftp")
    parser.add_argument("--noautoconfig", action="store_true", help="Don't parse autoconfig")
    parser.add_argument("--noserverinfo", action="store_true", help="Don't parse serverinfo")
    parser.add_argument("--noevents", action="store_true", help="Don't parse events")
    parser.add_argument("--nochangelog", action="store_true", help="Don't parse changelog")
    parser.add_argument("--nosync", action="store_true", help="Don't parse sync")
    args = parser.parse_args()

    base_path = os.path.abspath(args.path)
    try:
        ensure_directory_exists(base_path)
    except FileNotFoundError as exc:
        sys.exit(str(exc))

    scheme: str = args.scheme.capitalize()

    pAutoconfig = not args.noautoconfig
    pServerinfo = not args.noserverinfo
    pEvents = not args.noevents
    pChangelog = not args.nochangelog
    pSync = not args.nosync

    x = repository.parse(base_path, scheme, parseAutoconf=pAutoconfig, parseServerinfo=pServerinfo,
                         parseEvents=pEvents, parseChangelog=pChangelog, parseSync=pSync)
    x["TYPE"] = "A3S"
    x["VERSION"] = "1.0.0"  # Change major on any change, that breaks json parsing !
    x_j = json.dumps(x, indent=True)

    with open(args.filename, "w") as f:
        f.write(x_j)
