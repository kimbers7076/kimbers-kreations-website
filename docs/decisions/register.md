# Decision register

This register tracks architectural and operational decisions. Accepted
architectural decisions are documented in immutable ADRs; a superseding ADR
replaces an earlier decision without rewriting its history.

| ID | Decision | Status | Record or target phase |
| --- | --- | --- | --- |
| D-001 | Django/Wagtail modular monolith and foundation stack | Accepted | [ADR 0001](../adr/0001-django-wagtail-modular-monolith.md) |
| D-002 | Production hosting provider | Pending | Production readiness |
| D-003 | S3-compatible media provider and CDN | Pending | Catalog/media phase |
| D-004 | Background-work mechanism | Pending | First concrete asynchronous requirement |
| D-005 | Transactional email provider | Pending | Customer communication phase |
| D-006 | Monitoring and error-reporting provider | Pending | Production readiness |
| D-007 | Admin roles and MFA approach | Pending | Administration/security phase |
| D-008 | Production backup and restoration service levels | Pending | Production readiness |
| D-009 | Browser and assistive-technology support matrix | Pending | Design-system phase |
| D-010 | Production process server and platform topology | Pending | Deployment design |

Business, branding, legal, shipping, return, tax, product, and payment-method
decisions remain explicitly outside the Phase 1 technical foundation.
