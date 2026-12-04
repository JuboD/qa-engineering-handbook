# ADR 0001: Modular documentation-first handbook

- **Status:** Accepted
- **Date:** 2026-12-05

## Context

The handbook will cover several platforms and quality disciplines, with reusable resources and eventual runnable exercises. A single large document would make navigation, review, and maintenance harder. The initial repository should represent its actual maturity.

## Decision

Use focused Markdown modules, organized by domain, and separate case studies, reusable resources, and runnable examples when they are ready. Keep the QA Engineering Lab and a potential MkDocs/GitHub Pages site as later milestones. Publish no empty chapter placeholders. Apply CC BY 4.0 to original prose and MIT to original code, with third-party exceptions identified explicitly.

## Consequences

- Focused changes are easier to review and link, but cross-cutting material needs clear ownership and links to avoid duplication.
- Navigation must evolve alongside content; prospective paths must not be presented as working links.
- Separate code and prose licensing requires clear treatment of embedded snippets and third-party assets.
- A deferred lab and website keep the foundation small but provide no executable exercises or hosted navigation yet.

## Alternatives considered

- **One monolithic handbook:** simple initially, but harder to maintain and review at the intended scope.
- **Website and lab first:** useful eventually, but would impose tooling and maintenance before content requirements are established.
