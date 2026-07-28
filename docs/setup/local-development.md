# Local development

## Prerequisites

- Docker with Docker Compose
- `uv` when running Python commands directly on the host
- Git

Docker Compose runs PostgreSQL and the Django development server. No locally
installed PostgreSQL is required.

## Configure the environment

Copy the tracked template:

```bash
cp .env.example .env
```

Replace all `replace-*` values. Values in `.env` are local credentials and are
ignored by Git. Do not reuse them outside local development.

The checked-in Compose configuration overrides `POSTGRES_HOST` to `db` for the
web container. When running Django on the host, set `POSTGRES_HOST=127.0.0.1`.

## Start the application

```bash
docker compose up --build
```

The database must become healthy before the web service starts. The web
service applies migrations and then listens at <http://localhost:8000>.

Verify readiness:

```bash
curl --fail http://localhost:8000/health/
```

The response is intentionally small and does not expose configuration or
database details.

## Administrative user

Create an owner account only in a trusted local environment:

```bash
docker compose exec web uv run --locked python manage.py createsuperuser
```

Wagtail administration is available at <http://localhost:8000/admin/>.

## Run commands on the host

Start only PostgreSQL:

```bash
docker compose up -d db
```

Then use the same locked dependencies:

```bash
POSTGRES_HOST=127.0.0.1 uv sync --locked
POSTGRES_HOST=127.0.0.1 uv run python manage.py migrate
POSTGRES_HOST=127.0.0.1 uv run pytest
```

## Stop services

```bash
docker compose down
```

The named PostgreSQL volume is retained. Removing that volume destroys local
data and must be an explicit decision.

## Troubleshooting

- Confirm `.env` exists and contains no `replace-*` values.
- Inspect service state with `docker compose ps`.
- Inspect non-sensitive logs with `docker compose logs web db`.
- Do not paste `.env` contents or credentials into issues or chat.
