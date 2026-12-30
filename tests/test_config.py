import os
from collections.abc import Iterator
from pathlib import Path

import pytest
from fastapi.testclient import TestClient
from pydantic import ValidationError

from app.core.config import Settings, get_settings
from app.main import create_app


@pytest.fixture(autouse=True)
def isolated_settings(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> Iterator[None]:
    for key in list(os.environ):
        if key.upper().startswith("SHOPFLOW_"):
            monkeypatch.delenv(key, raising=False)

    monkeypatch.chdir(tmp_path)
    get_settings.cache_clear()
    yield
    get_settings.cache_clear()


def test_default_settings() -> None:
    settings = Settings(_env_file=None)

    assert settings.app_name == "ShopFlow API"
    assert settings.environment == "development"
    assert settings.debug is False
    assert settings.docs_enabled is True


def test_dotenv_values_are_loaded(tmp_path: Path) -> None:
    env_file = tmp_path / ".env"
    env_file.write_text(
        "SHOPFLOW_ENVIRONMENT=testing\nSHOPFLOW_DOCS_ENABLED=false\n",
        encoding="utf-8",
    )

    settings = Settings(_env_file=env_file)

    assert settings.environment == "testing"
    assert settings.docs_enabled is False


def test_os_environment_overrides_dotenv(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    env_file = tmp_path / ".env"
    env_file.write_text("SHOPFLOW_ENVIRONMENT=development\n", encoding="utf-8")
    monkeypatch.setenv("SHOPFLOW_ENVIRONMENT", "testing")

    assert Settings(_env_file=env_file).environment == "testing"


def test_constructor_overrides_os_environment(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("SHOPFLOW_ENVIRONMENT", "development")

    settings = Settings(_env_file=None, environment="testing")

    assert settings.environment == "testing"


def test_invalid_environment_is_rejected(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("SHOPFLOW_ENVIRONMENT", "invalid")

    with pytest.raises(ValidationError, match="environment"):
        Settings(_env_file=None)


def test_invalid_boolean_is_rejected(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("SHOPFLOW_DEBUG", "maybe")

    with pytest.raises(ValidationError, match="debug"):
        Settings(_env_file=None)


def test_production_debug_is_rejected() -> None:
    with pytest.raises(ValidationError, match="Debug mode must be disabled"):
        Settings(_env_file=None, environment="production", debug=True)


def test_settings_are_cached() -> None:
    assert get_settings() is get_settings()


def test_docs_can_be_disabled_without_disabling_health() -> None:
    settings = Settings(_env_file=None, docs_enabled=False)

    with TestClient(create_app(settings)) as client:
        for path in ("/docs", "/redoc", "/openapi.json"):
            assert client.get(path).status_code == 404

        assert client.get("/health/live").status_code == 200


def test_factory_uses_injected_settings() -> None:
    settings = Settings(_env_file=None, app_name="ShopFlow Test API")

    with TestClient(create_app(settings)) as client:
        response = client.get("/openapi.json")

    assert response.status_code == 200
    assert response.json()["info"]["title"] == "ShopFlow Test API"
