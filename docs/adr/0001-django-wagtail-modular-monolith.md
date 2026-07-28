# ADR 0001: Django/Wagtail modular monolith

- Status: Accepted
- Date: 2026-07-27
- Deciders: Project owner

## Context

Kimbers Kreations needs an accessible, photo-focused handmade-jewelry
storefront with owner-friendly product and content management. Later phases
require customer accounts, custom requests, Stripe-hosted Checkout, reliable
order recording, and transactionally safe reservations for one-of-a-kind
inventory.

The project favors maintainability, clear security boundaries, hosting
portability, and a manageable owner workflow over a highly interactive
client-side application.

## Decision

Build a single modular monolith using:

- Django and Wagtail;
- PostgreSQL as the database in every environment;
- server-rendered Django templates;
- minimal progressive JavaScript;
- Docker Compose for reproducible local development;
- `uv`, `pyproject.toml`, and a committed `uv.lock`;
- mutually compatible supported stable versions, preferring LTS releases;
- WCAG 2.2 AA as the public storefront accessibility target;
- hosting neutrality as a strong preference.

The initial supported line is Django 5.2 LTS with Wagtail 7.4 LTS on Python
3.13. Dependency ranges express the supported release line and `uv.lock`
records the exact resolved versions.

Stripe-hosted Checkout and S3-compatible media storage are future integration
boundaries, not Phase 1 dependencies.

## Consequences

### Positive

- A single runtime and deployment reduce operational complexity.
- Django transactions and PostgreSQL constraints suit limited inventory.
- Wagtail provides a capable owner-facing content and image interface.
- Server rendering supports performance, resilience, and accessible markup.
- Open-source components and conventional deployment preserve hosting choice.

### Negative

- Commerce behavior and owner workflows require intentional custom development.
- The team must maintain Python, Django, Wagtail, and PostgreSQL expertise.
- Wagtail's generic editing interfaces will need tailoring for store operations.
- A monolith requires disciplined module boundaries as the project grows.

### Risks and mitigations

- Premature coupling: keep business capabilities in explicit Django apps and
  document boundaries.
- Accessibility assumptions: combine automated checks with manual evaluation.
- Inventory races: require PostgreSQL-backed transactional integration tests.
- Vendor lock-in through later integrations: define adapters and record provider
  choices in separate ADRs.

## Alternatives considered

- Next.js with Payload CMS: strong TypeScript experience and admin interface,
  but a faster-moving client/server ecosystem and currently basic inventory
  behavior.
- Laravel with Filament: excellent administration and a close second, but
  Wagtail better matches the content- and photography-led owner workflow.

## Follow-up

- Establish the governed repository and automated quality gates.
- Record provider and infrastructure decisions only when concrete requirements
  arise.
- Review the supported dependency line regularly and upgrade through verified,
  dedicated changes.
