from collections.abc import Iterator
from contextlib import AbstractContextManager
from typing import Any

import pytest
from django.db import DatabaseError
from django.test import Client
from django.urls import reverse


@pytest.mark.django_db
def test_health_check_reports_ready_with_postgresql(client: Client) -> None:
    """The project loads and its readiness check can query PostgreSQL."""
    response = client.get(reverse("core:health"))

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


class _UnavailableDatabase:
    def cursor(self) -> AbstractContextManager[Iterator[Any]]:
        raise DatabaseError


def test_health_check_fails_closed_without_database(
    client: Client,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Readiness does not leak database errors when PostgreSQL is unavailable."""
    monkeypatch.setattr(
        "apps.core.views.connections",
        {"default": _UnavailableDatabase()},
    )

    response = client.get(reverse("core:health"))

    assert response.status_code == 503
    assert response.json() == {"status": "unavailable"}
