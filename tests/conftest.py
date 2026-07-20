import pytest

from sentinel.config import load_config
from sentinel.fixtures import seed_repository


@pytest.fixture
def repo():
    return seed_repository()


@pytest.fixture
def config():
    return load_config()
