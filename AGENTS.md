# Repository working agreement

These instructions apply to the entire repository.

## Scope and architecture

- Preserve the approved single Django/Wagtail modular monolith.
- Use PostgreSQL in local development, tests, CI, staging, and production.
- Do not add a SQLite fallback.
- Prefer server-rendered Django templates and semantic HTML.
- Add client-side JavaScript only when progressive enhancement provides a
  concrete user benefit.
- Treat WCAG 2.2 AA as the storefront accessibility target.
- Keep hosting portable unless an accepted ADR records a justified exception.
- Do not create future domain apps until current work needs them.

## Safety and data

- Never commit secrets, real credentials, customer information, database
  exports, uploaded media, or payment data.
- Use environment variables for environment-specific and secret values.
- Never collect or store card numbers. Future payment work must use
  Stripe-hosted Checkout and verified, idempotent webhooks.
- Preserve existing work and avoid destructive Git or filesystem operations
  without explicit approval.
- Do not invent branding, content, prices, policies, or business rules.

## Changes

- Read the relevant documentation and ADRs before changing architecture.
- Record meaningful technical decisions as ADRs.
- Keep commits small, understandable, and verified.
- Include migrations for model changes and review them before committing.
- Update project status and relevant documentation with each phase.
- Add or update tests for behavioral changes.

## Required verification

Run checks relevant to the change. The full baseline is:

```bash
uv lock --check
uv run ruff format --check .
uv run ruff check .
uv run djlint templates --check
uv run mypy .
uv run python manage.py check --settings=config.settings.test
uv run pytest
```

Database-dependent checks must run against PostgreSQL.
