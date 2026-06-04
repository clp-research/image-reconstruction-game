import os
import requests
from urllib.parse import urlparse
from tempfile import NamedTemporaryFile, gettempdir
from pathlib import Path


_TEMP_DIR = Path(gettempdir())


def is_url(s):
    """
    Check if a string is a URL. Used to determine how to load images.
    """
    return urlparse(s).scheme in ("http", "https")


def resolve_to_local_path(path_or_url):
    """
    If path_or_url is a URL, download it to a temp file and return its path.
    If it's already a local path, return it unchanged.
    """
    if is_url(path_or_url):
        response = requests.get(path_or_url, timeout=10)
        response.raise_for_status()

        suffix = Path(urlparse(path_or_url).path).suffix or ".img"
        tmp_file = NamedTemporaryFile(delete=False, suffix=suffix)
        tmp_file.write(response.content)
        tmp_file.close()
        return tmp_file.name

    return path_or_url


def cleanup_temp_path(path):
    """
    Delete the file stored in input path if it is inside the system's temp directory.
    Does nothing for regular files.
    """
    path = Path(path)
    if _TEMP_DIR in path.parents:
        path.unlink()
