# Roadmap

The sequence is directional. Each phase requires acceptance criteria and may
produce new ADRs before implementation.

1. **Governed foundation** — repository, environments, PostgreSQL, quality
   gates, CI, documentation, health monitoring.
2. **Design system and public shell** — approved design inputs, semantic
   components, navigation, responsive behavior, accessibility and performance
   budgets.
3. **Catalog and product administration** — products, categories, photographs,
   attributes, sizing, availability, and owner workflows.
4. **Cart and inventory reservations** — server-validated carts, PostgreSQL
   constraints, temporary reservations, expiration, and concurrency tests.
5. **Stripe Checkout and orders** — hosted Checkout, verified idempotent
   webhooks, order recording, confirmations, and reconciliation.
6. **Fulfillment and order status** — owner workflow, tracking, notifications,
   and secure customer status access.
7. **Customer accounts** — registration, verification, reset, profiles,
   addresses, and history.
8. **Custom-order requests** — structured requests and optional reference
   images without automatic acceptance or charging.
9. **Information and administrative completion** — approved informational and
   policy content, permissions, refunds, and operating documentation.
10. **Production readiness** — threat model, accessibility review, performance,
    backups, monitoring, staging, migration rehearsal, and rollback planning.
11. **Launch and stabilization** — production cutover, reconciliation,
    monitoring, and post-launch review.

Only Phase 1 is authorized at present.
