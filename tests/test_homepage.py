import pytest
from django.test import Client
from django.urls import reverse


def test_homepage_returns_success_and_displays_business_name(client: Client) -> None:
    response = client.get(reverse("core:home"))

    assert response.status_code == 200
    assert b"<h1" in response.content
    assert b"Kimbers Kreations" in response.content


def test_homepage_contains_accessible_primary_navigation(client: Client) -> None:
    response = client.get(reverse("core:home"))

    assert response.status_code == 200
    assert b'<nav class="primary-nav" aria-label="Primary">' in response.content

    expected_navigation = (
        ("Home", "core:home"),
        ("Shop", "core:shop"),
        ("Custom Orders", "core:custom-orders"),
        ("Order Status", "core:order-status"),
        ("About", "core:about"),
        ("Contact", "core:contact"),
    )
    for label, route_name in expected_navigation:
        assert f'href="{reverse(route_name)}"'.encode() in response.content
        assert label.encode() in response.content


@pytest.mark.parametrize(
    "route_name",
    (
        "core:shop",
        "core:custom-orders",
        "core:order-status",
        "core:about",
        "core:contact",
    ),
)
def test_unimplemented_navigation_destinations_are_safe(
    client: Client,
    route_name: str,
) -> None:
    response = client.get(reverse(route_name))

    assert response.status_code == 200
    assert b"safe temporary destination" in response.content
