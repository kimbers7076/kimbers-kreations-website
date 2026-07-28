# Security and secrets

## Rules

- Keep secrets out of Git, documentation, fixtures, logs, screenshots, and
  test snapshots.
- Commit variable names and safe descriptions only in `.env.example`.
- Use separate credentials for local, CI, staging, and production.
- Grant each runtime the least database and infrastructure access it needs.
- Rotate credentials immediately after suspected exposure.
- Treat history as exposed even if a secret is removed in a later commit.
- Never place payment card data in the application, database, or logs.
- Never use production customer data for local development or CI.

## Environment configuration

Local values belong in the ignored `.env` file. CI uses test-only workflow
environment values. Production values must be supplied by the eventual hosting
platform's secret-management facility.

Production settings fail closed when `DJANGO_SECRET_KEY`,
`DJANGO_ALLOWED_HOSTS`, or `DJANGO_CSRF_TRUSTED_ORIGINS` is absent.

## Database

PostgreSQL is required everywhere. Production connections default to requiring
TLS. Database backups, restoration exercises, retention, and credential
rotation procedures must be completed before launch.

## Health endpoint

`/health/` verifies that the process can query PostgreSQL. It returns only a
generic status and HTTP status code, never exception messages, credentials,
versions, hostnames, or connection details.

## Deferred security work

Before production:

- complete a threat model;
- define admin roles and multifactor authentication;
- choose secure production secret storage;
- select monitoring and alerting;
- define audit, retention, backup, and restoration procedures;
- configure the production proxy and HTTPS/HSTS policy;
- review Django's deployment checks;
- define upload validation before accepting any customer file;
- document Stripe webhook signature verification and idempotency.
