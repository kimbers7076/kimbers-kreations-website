# Project status

Last updated: 2026-07-27

## Current phase

Phase 2 — design system and public shell.

## Approved

- Django with Wagtail
- PostgreSQL in every environment
- Single modular monolith
- Server-rendered templates and minimal progressive JavaScript
- Docker Compose local development
- `uv` dependency management with committed lockfile
- WCAG 2.2 AA storefront target
- Strong preference for hosting neutrality
- Stripe-hosted Checkout and S3-compatible media in later phases

## Implemented

- Repository governance
- Environment-specific settings
- PostgreSQL local services
- Baseline health check, test, static checks, and CI
- Foundation documentation
- Responsive, server-rendered public homepage
- Accessible primary navigation and safe placeholder destinations
- Temporary royal-purple, royal-blue, and black visual tokens

## Verification

- The complete baseline passes locally: lockfile validation, formatting,
  linting, template checks, strict type checking, and Django system checks.
- Docker Compose startup, PostgreSQL health, migrations, the live ready health
  response, and the complete PostgreSQL-backed test suite have been verified.
- The test suite passes under the test settings with 100% statement coverage.
- The homepage, stylesheet, health endpoint, and every primary-navigation
  destination return successful live responses.
- Desktop and mobile renders have been inspected at 1440- and 390-pixel
  viewport widths. The mobile layout has no horizontal overflow, navigation
  targets are at least 44 pixels high, keyboard focus is visible, and key
  foreground/background contrast ratios are 7.56:1 or greater.

## Not started

No catalog, inventory, cart, payment, order, customer, custom-order workflow,
or final storefront design has been implemented.

## Known limitations

- Production hosting and operational providers are undecided.
- Media remains local-only until the media-storage phase.
- No production email, background work, monitoring, or analytics exists.
- Logo, photography, final design values, broader branding, business content,
  business rules, and policies remain unapproved.
- The current supported Wagtail/treebeard combination emits two forward-looking
  Treebeard 6 manager warnings. Treebeard is locked below version 6 through
  Wagtail's dependency constraints; the warnings are not silenced.
