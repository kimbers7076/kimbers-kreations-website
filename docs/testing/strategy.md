# Testing strategy

## Goals

Tests protect business correctness, accessibility, security boundaries, and
the owner workflow. They should be deterministic, readable, and proportional
to risk.

## Foundation checks

- Ruff formatting and Python linting
- djLint Django-template formatting
- mypy static type checking with Django support
- Django system checks
- pytest with pytest-django
- Migration consistency checks
- `uv.lock` consistency

All Django tests use PostgreSQL. SQLite is not a permitted shortcut because it
does not reproduce the transactional and locking behavior future inventory
work depends on.

## Test layers

- Unit tests: pure business rules and value objects.
- Integration tests: Django ORM, PostgreSQL constraints, administration, and
  integration boundaries.
- Browser tests: critical owner and customer journeys.
- Accessibility tests: automated WCAG checks plus keyboard and screen-reader
  review; automation alone cannot establish WCAG conformance.
- Security tests: authorization, upload validation, webhook verification,
  idempotency, and data exposure.

Only the foundation integration test exists in Phase 1. Later layers will be
introduced when there is behavior for them to verify.

## Commands

Run the full baseline from the repository root:

```bash
uv lock --check
uv run ruff format --check .
uv run ruff check .
uv run djlint templates --check
uv run mypy .
uv run python manage.py check --settings=config.settings.test
uv run python manage.py makemigrations --check --dry-run \
  --settings=config.settings.test
uv run pytest
```

CI provisions a disposable PostgreSQL service and uses clearly non-production
test values.
