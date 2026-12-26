import sys
from importlib.metadata import version


def test_python_version() -> None:
    assert sys.version_info[:2] == (3, 12)


def test_virtual_environment() -> None:
    assert sys.prefix != sys.base_prefix


def test_runtime_dependencies_are_installed() -> None:
    assert version("fastapi")
    assert version("uvicorn")
