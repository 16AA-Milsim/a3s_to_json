#!/usr/bin/env python
import gzip
import os
import shutil
import tempfile


def open_local_a3s(path: str) -> str:
    """
    Reads a gzipped .a3s file from disk, expands it to a temporary
    file on disk for downstream parsers, and returns the temp path.
    """
    tmp_fd, tmp_name = tempfile.mkstemp(suffix=".pyJParse")
    os.close(tmp_fd)
    with gzip.open(path, "rb") as gz_source, open(tmp_name, "wb") as tmp_out:
        shutil.copyfileobj(gz_source, tmp_out)
    return tmp_name


def cleanup_temp(file_path: str):
    if os.path.exists(file_path):
        os.remove(file_path)

