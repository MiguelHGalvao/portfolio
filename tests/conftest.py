import pytest

from app.build import build


@pytest.fixture(scope="session")
def site(tmp_path_factory):
    path = tmp_path_factory.mktemp("preview")
    build(path)
    return path
