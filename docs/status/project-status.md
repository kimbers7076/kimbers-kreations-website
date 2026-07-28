# Project status

Last updated: 2026-07-27

## Current phase

Phase 1 — governed project foundation.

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

## Verification

- Lockfile, formatting, linting, type checking, template checks, Django system
  checks, Compose YAML parsing, WSGI application loading, and the
  database-unavailable health path have been verified locally.
- Docker and PostgreSQL are not installed on the current host. Compose startup,
  migrations, the ready health response, and the complete PostgreSQL-backed
  test suite remain to be run when that prerequisite is available.

## Not started

No catalog, inventory, cart, payment, order, customer, custom-order, or final
storefront feature has been implemented.

## Known limitations

- Production hosting and operational providers are undecided.
- Media remains local-only until the media-storage phase.
- No production email, background work, monitoring, or analytics exists.
- Branding, content, business rules, and policies remain unapproved.
- The current supported Wagtail/treebeard combination emits two forward-looking
  Treebeard 6 manager warnings. Treebeard is locked below version 6 through
  Wagtail's dependency constraints; the warnings are not silenced.
