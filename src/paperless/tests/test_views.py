from pathlib import Path

from django.test import Client
from pytest_django.fixtures import Settings


def test_favicon_view(
    client: Client,
    tmp_path: Path,
    settings: Settings,
) -> None:
    # HLB-DMS: /favicon.ico serves the HLB logo PNG
    favicon_path = tmp_path / "paperless" / "img" / "HLB-logo.png"
    favicon_path.parent.mkdir(parents=True)
    favicon_path.write_bytes(b"FAKE ICON DATA")

    settings.STATIC_ROOT = tmp_path

    response = client.get("/favicon.ico")
    assert response.status_code == 200
    assert response["Content-Type"] == "image/png"
    assert b"".join(response.streaming_content) == b"FAKE ICON DATA"


def test_favicon_view_missing_file(
    client: Client,
    tmp_path: Path,
    settings: Settings,
) -> None:
    settings.STATIC_ROOT = tmp_path
    response = client.get("/favicon.ico")
    assert response.status_code == 404
