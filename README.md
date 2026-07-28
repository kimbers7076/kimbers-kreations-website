# Kimbers Kreations Website

The future independent storefront for Kimbers Kreations, a handmade-jewelry
business.

This repository is currently in Phase 1: governed project foundation. Product
catalog, commerce, customer accounts, custom orders, and final storefront
design are intentionally out of scope at this stage.

## Technology

- Django 5.2 LTS
- Wagtail 7.4 LTS
- PostgreSQL in every environment
- Server-rendered Django templates with minimal progressive JavaScript
- Docker Compose for reproducible local development
- `uv` for Python dependency and environment management

See [ADR 0001](docs/adr/0001-django-wagtail-modular-monolith.md) for the
accepted architecture decision.

## Quick start

1. Copy the environment template:

   ```bash
   cp .env.example .env
   ```

2. Replace every `replace-*` value in `.env` with a local-only value.

3. Start PostgreSQL and Django:

   ```bash
   docker compose up --build
   ```

4. In another terminal, apply migrations if the web container has not already
   done so:

   ```bash
   docker compose exec web uv run --locked python manage.py migrate
   ```

5. Open the health check at <http://localhost:8000/health/>.

Detailed instructions are in
[docs/setup/local-development.md](docs/setup/local-development.md).

## Common checks

```bash
uv lock --check
uv run ruff format --check .
uv run ruff check .
uv run djlint templates --check
uv run mypy .
uv run python manage.py check --settings=config.settings.test
uv run pytest
```

The test settings still require PostgreSQL. Start the database with
`docker compose up -d db` before running tests on the host.

## Documentation

- [Architecture overview](docs/architecture/overview.md)
- [Local development](docs/setup/local-development.md)
- [Testing strategy](docs/testing/strategy.md)
- [Security and secrets](docs/security/secrets.md)
- [Decision register](docs/decisions/register.md)
- [Project status](docs/status/project-status.md)
- [Roadmap](docs/status/roadmap.md)

## Security

Never commit `.env`, credentials, payment keys, customer data, production
exports, or uploaded media. Report suspected exposure immediately and rotate
the affected credential; deleting it in a later commit is not sufficient.
