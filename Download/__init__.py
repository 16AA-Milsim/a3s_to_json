#!/usr/bin/env python
import gzip
import os
import shutil
import tempfile


def downloadFile(path: str) -> str:
    """
    Reads a gzipped .a3s file from disk, expands it, and stores the temporary
    deserialized payload on disk for downstream parsers.
    """
    tmp_fd, tmp_name = tempfile.mkstemp(suffix=".pyJParse")
    os.close(tmp_fd)
    with gzip.open(path, "rb") as gz_source, open(tmp_name, "wb") as tmp_out:
        shutil.copyfileobj(gz_source, tmp_out)
    return tmp_name


def cleanup(file_path):
    if os.path.exists(file_path):
        os.remove(file_path)
