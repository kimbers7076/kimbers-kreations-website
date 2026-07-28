# Kimbers Kreations Website

The official website and future online storefront for **Kimbers Kreations**, an independent handmade-jewelry business.

This project will provide a warm, welcoming, and photo-focused shopping experience where customers can browse handcrafted jewelry, purchase available pieces, request custom creations, and follow the status of their orders.

## Project status

The project is currently in its foundation phase. The architecture and initial technology stack have been approved, but the storefront and commerce features have not yet been implemented.

The first development milestone will establish the governed Django/Wagtail project, PostgreSQL development environment, automated checks, documentation, and security foundations.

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

- Python
- Django
- Wagtail
- PostgreSQL
- Server-rendered Django templates
- Minimal progressive JavaScript
- Docker Compose for reproducible local development
- `uv` for Python dependency management
- Stripe-hosted Checkout in a later commerce phase
- S3-compatible media storage in a later production phase

The application will be developed as a single modular monolith. Business areas will remain separated within the codebase without introducing independently deployed services before they are needed.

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

Local setup instructions will be added when the Phase 1 application foundation and Docker Compose environment are created.

The planned local environment will use PostgreSQL rather than SQLite so that development and testing exercise the same transaction and locking behavior required in production.

## Documentation and governance

The repository will include maintained documentation for:

- Architecture and data design
- Local setup and testing
- Deployment and operations
- Security, secrets, and payment webhooks
- Architecture Decision Records
- Project status and roadmap

Contributors and coding agents must follow the repository’s `AGENTS.md` instructions once that file is established.

## Security

Do not commit:

- `.env` files
- Secret keys or access tokens
- Stripe credentials or webhook secrets
- Database passwords
- Customer names, addresses, order details, or uploaded reference images
- Production backups or database exports

Security concerns should be documented and addressed before affected features are released.

## Repository

[github.com/kimbers7076/kimbers-kreations-website](https://github.com/kimbers7076/kimbers-kreations-website)
