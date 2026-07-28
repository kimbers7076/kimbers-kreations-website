# Kimbers Kreations Website

The official website and future online storefront for **Kimbers Kreations**, an independent handmade-jewelry business.

This project will provide a warm, welcoming, and photo-focused shopping experience where customers can browse handcrafted jewelry, purchase available pieces, request custom creations, and follow the status of their orders.

## Project status

The governed Phase 1 foundation is complete. Phase 2 now includes the first
responsive public homepage and accessible navigation. Catalog and commerce
features have not yet been implemented.

Product catalog, commerce, customer accounts, custom orders, and final storefront design remain intentionally out of scope until their phases are authorized.

## Project goals

- Present Kimbers Kreations and its handmade jewelry professionally
- Make products and photographs easy for the store owner to manage
- Provide an accessible, mobile-first experience
- Support ready-made, made-to-order, and one-of-a-kind jewelry
- Collect required sizing and customization information
- Prevent one-of-a-kind products from being sold twice
- Use Stripe-hosted Checkout without collecting or storing card numbers
- Provide reliable order recording, fulfillment tracking, and customer updates
- Support custom-order requests without automatically accepting or charging for them
- Keep the application maintainable and reasonably independent of any single hosting provider

## Planned storefront

The public website is expected to include:

- Home
- Shop
- Custom Orders
- Order Status
- About
- Contact
- Customer Account
- Cart

Planned shop categories include bracelets, necklaces, new arrivals, one-of-a-kind pieces, and all jewelry.

Product pages will eventually include item numbers, product names, multiple photographs, handmade descriptions, materials, colors, accents, hardware, style, availability, pricing, sizing or customization fields, and a handmade-variation notice.

## Approved technology

- Python 3.13
- Django 5.2 LTS
- Wagtail 7.4 LTS
- PostgreSQL in every environment
- Server-rendered Django templates with minimal progressive JavaScript
- Docker Compose for reproducible local development
- `uv` for Python dependency and environment management
- Stripe-hosted Checkout in a later commerce phase
- S3-compatible media storage in a later production phase

The application will be developed as a single modular monolith. Business areas will remain separated within the codebase without introducing independently deployed services before they are needed.

See [ADR 0001](docs/adr/0001-django-wagtail-modular-monolith.md) for the accepted architecture decision.

## Engineering principles

- PostgreSQL is the source of truth for products, inventory, reservations, and orders.
- Payment is recorded only after a signed Stripe webhook has been verified.
- Payment-event processing must be idempotent and safe when events are duplicated or arrive out of order.
- Database transactions and constraints must provide the final protection against double-selling limited inventory.
- Card numbers never pass through or remain in this application.
- Secrets, credentials, customer information, generated media, and local environment files must never be committed to Git.
- Accessibility targets WCAG 2.2 Level AA.
- The storefront will use semantic HTML, responsive images, and minimal client-side code.
- Meaningful technical decisions will be documented with Architecture Decision Records.
- Changes should be small, understandable, tested, and verified before being committed.

## Planned development phases

1. Business and customer-experience discovery
2. Governed repository and application foundation
3. Accessible design system and public site shell
4. Product catalog and owner product management
5. Cart and temporary inventory reservations
6. Stripe Checkout and automatic order recording
7. Fulfillment and order-status tracking
8. Customer accounts
9. Custom-order request workflow
10. Information pages, policies, and administrative completion
11. Production readiness, launch, and stabilization

The exact scope of each phase will be reviewed before implementation. Branding, pricing, shipping rules, return policies, legal language, and other business decisions will not be invented by the development process.

## Local development

1. Copy the environment template:

   ```bash
   cp .env.example .env
   ```

2. Replace every `replace-*` value in `.env` with a local-only value.

3. Start PostgreSQL and Django:

   ```bash
   docker compose up --build
   ```

4. In another terminal, apply migrations if the web container has not already done so:

   ```bash
   docker compose exec web uv run --locked python manage.py migrate
   ```

5. Open the health check at <http://localhost:8000/health/>.

Detailed instructions are in [docs/setup/local-development.md](docs/setup/local-development.md). PostgreSQL is used rather than SQLite so development and testing exercise the required database behavior.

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

The test settings require PostgreSQL. Start the database with `docker compose up -d db` before running tests on the host.

## Documentation and governance

The repository includes maintained documentation for:

- Architecture and data design
- Local setup and testing
- Deployment and operations
- Security, secrets, and payment webhooks
- Architecture Decision Records
- Project status and roadmap

- [Architecture overview](docs/architecture/overview.md)
- [Local development](docs/setup/local-development.md)
- [Testing strategy](docs/testing/strategy.md)
- [Security and secrets](docs/security/secrets.md)
- [Decision register](docs/decisions/register.md)
- [Project status](docs/status/project-status.md)
- [Roadmap](docs/status/roadmap.md)

Contributors and coding agents must follow the established `AGENTS.md` instructions.

## Security

Do not commit:

- `.env` files
- Secret keys or access tokens
- Stripe credentials or webhook secrets
- Database passwords
- Customer names, addresses, order details, or uploaded reference images
- Production backups or database exports

Security concerns should be documented and addressed before affected features are released. Report suspected credential exposure immediately and rotate the affected credential; deleting it in a later commit is not sufficient.

## Repository

[github.com/kimbers7076/kimbers-kreations-website](https://github.com/kimbers7076/kimbers-kreations-website)
