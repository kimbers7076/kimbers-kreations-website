from django.db import DatabaseError, connections
from django.http import HttpRequest, HttpResponse, JsonResponse
from django.shortcuts import render

# Temporary Phase 2 destination copy. Replace it only when approved content and
# the corresponding business capability are implemented.
PLACEHOLDER_PAGES: dict[str, tuple[str, str]] = {
    "shop": (
        "Shop",
        "The product catalog has not been implemented yet. This is a safe temporary destination.",
    ),
    "custom-orders": (
        "Custom Orders",
        "The custom-order request experience is planned for a later phase. "
        "This is a safe temporary destination.",
    ),
    "order-status": (
        "Order Status",
        "Order-status access will be added with the order and fulfillment work. "
        "This is a safe temporary destination.",
    ),
    "about": (
        "About",
        "Approved business information has not been provided yet. "
        "This is a safe temporary destination.",
    ),
    "contact": (
        "Contact",
        "Contact details and the contact experience have not been approved yet. "
        "This is a safe temporary destination.",
    ),
}


def home(request: HttpRequest) -> HttpResponse:
    """Render the public storefront homepage."""
    return render(
        request,
        "core/home.html",
        {"current_page": "home"},
    )


def placeholder_page(request: HttpRequest, page_key: str) -> HttpResponse:
    """Render an explicit temporary destination for unfinished navigation."""
    title, message = PLACEHOLDER_PAGES[page_key]
    return render(
        request,
        "core/placeholder.html",
        {
            "current_page": page_key,
            "page_title": title,
            "placeholder_message": message,
        },
    )


def health_check(request: HttpRequest) -> JsonResponse:
    """Report application readiness without exposing infrastructure details."""
    del request

    try:
        with connections["default"].cursor() as cursor:
            cursor.execute("SELECT 1")
            cursor.fetchone()
    except DatabaseError:
        return JsonResponse({"status": "unavailable"}, status=503)

    return JsonResponse({"status": "ok"})
