from django.urls import path

from .views import health_check, home, placeholder_page

app_name = "core"

urlpatterns = [
    path("", home, name="home"),
    path("shop/", placeholder_page, {"page_key": "shop"}, name="shop"),
    path(
        "custom-orders/",
        placeholder_page,
        {"page_key": "custom-orders"},
        name="custom-orders",
    ),
    path(
        "order-status/",
        placeholder_page,
        {"page_key": "order-status"},
        name="order-status",
    ),
    path("about/", placeholder_page, {"page_key": "about"}, name="about"),
    path("contact/", placeholder_page, {"page_key": "contact"}, name="contact"),
    path("health/", health_check, name="health"),
]
