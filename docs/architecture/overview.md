# Architecture overview

## Status

Accepted foundation architecture. See
[ADR 0001](../adr/0001-django-wagtail-modular-monolith.md).

## System shape

Kimbers Kreations is a single deployable Django/Wagtail modular monolith.
Business capabilities will be separated into Django application packages as
they are implemented, while sharing one runtime, one PostgreSQL database, and
one release process.

```text
Browser
   |
   v
Django/Wagtail application
   |-- server-rendered storefront
   |-- owner administration
   |-- health and future integration endpoints
   |
   v
PostgreSQL
```

Later phases are expected to add Stripe-hosted Checkout and S3-compatible media
storage through explicit integration boundaries. They are not part of the
Phase 1 runtime.

## Foundation modules

- `config`: environment-specific Django configuration and top-level routing.
- `apps.core`: the shared public shell, safe placeholder destinations, and
  health endpoint.

Future business modules will be created only when their phase begins. Planned
names in roadmap documents are not an instruction to create empty packages.

## Architectural rules

- PostgreSQL is the only database backend in every environment.
- Django templates are the default presentation layer.
- JavaScript is progressive enhancement, not a prerequisite for core journeys.
- Public storefront work targets WCAG 2.2 AA.
- Environment configuration is externalized; secrets do not enter Git.
- Infrastructure-specific decisions stay replaceable where practical.
- Cross-domain behavior must use explicit application services rather than
  hidden signal chains when ordering and failure behavior matter.
- Future payment and inventory operations must be idempotent, transactional,
  and auditable.

## Environment model

- `base`: settings common to every environment.
- `local`: developer-friendly behavior with PostgreSQL from Docker Compose.
- `test`: deterministic checks using PostgreSQL and non-production secrets.
- `production`: secure defaults and required environment configuration.

## Deferred components

Background jobs, email delivery, S3-compatible media, observability vendors,
and payment infrastructure require decisions in later phases. Redis, Celery,
and vendor SDKs are deliberately absent from the foundation.
