# Changelog

Notable project changes are recorded here. Dates use YYYY-MM-DD.

## [Unreleased]

### Added

- Chapter V service virtualization and dependency-failure guide covering test doubles, repeatable fault scenarios, pre-write and post-write timeout ambiguity, retry and deadline policies, independent ledger evidence, and backend environment isolation.
- Chapter V pagination, filtering, sorting, and query-semantics guide covering offset and cursor traversal, deterministic ordering, filter composition, OpenAPI query serialization, authorization boundaries, concurrent collection changes, error handling, and a fictional missing-record investigation.
- Chapter V asynchronous API, queue, and eventual-consistency testing guide covering event contracts, delivery semantics, correlation versus idempotency, retries, ordering, dead-letter handling, bounded convergence assertions, failure windows, observability, and a fictional investigation.
- Chapter V data-integrity, transaction, concurrency, and idempotency guide with business invariants, atomicity/failure cases, concurrency anomaly patterns, retry semantics, persistence constraints, asynchronous side effects, and a fictional oversell investigation.
- Chapter V authentication, authorization, and tenant-isolation testing guide with principal/action/resource matrices, credential lifecycle cases, object-level access, cross-tenant boundary coverage, synthetic fixtures, and evidence checklist.
- Chapter V index and API contract testing and schema validation guide covering OpenAPI 3.1.1, JSON Schema presence/nullability, HTTP method semantics, authorization, negative testing, and consumer compatibility.
- Chapter VII first fictional investigation case study on duplicate records after a retry, including evidence timeline, competing hypotheses, bounded causal finding, controlled regression matrix, and handoff checklist.
- Chapter VII root-cause verification and regression design guide with a fictional asynchronous search scenario and causal evidence checklist.
- Chapter VII defect reporting and severity assessment guide with an original report structure, triage criteria and fictional mobile example.
- Chapter VII index and evidence collection and defect isolation guide with a fictional retry investigation and reusable evidence record.
- Chapter IV device compatibility testing guide and reusable mobile regression checklist, completing the initial mobile topic collection.
- Chapter IV guides on push notification delivery and installation, updates, and data migration.
- Chapter IV guides on permissions, system interactions, and external link routing.
- Chapter IV index and guides on mobile platform architecture, lifecycle, and state restoration.
- Chapter III accessibility testing guide and reusable web regression checklist.
- Chapter III guides on network failure and recovery, HTTP caching, and service worker offline behavior.
- Chapter III guides on authentication, authorization, and session lifecycle testing, including access matrices and timeout boundaries.
- Chapter III guides on browser compatibility and navigation, routing, and history.
- Chapter III index and practical guides on responsive layout testing and form validation and submission.
- Chapter II guides on pairwise testing, exploratory testing, error guessing, negative testing and edge cases, and test oracles and invariants.
- Chapter II index and four practical guides on equivalence partitioning, boundary value analysis, decision tables, and state transition testing.
- Contribution issue forms, pull request template, security policy, and editor and ignore conventions.
- Handbook index, glossary, and reference directory.
- Chapter I navigation and guides on QA, QC, quality engineering, development and testing lifecycles, testing principles, test levels and types, and quality ownership.
- A reusable risk assessment worksheet for planning and release review.
- A practical risk-based testing guide with a fictional payment retry scenario, assessment guidance, and a release review checklist.
- Initial project overview, roadmap, contribution guidance, code of conduct, and licensing notices.
- Modular architecture and initial decision record.
- Documentation quality checks.

### Changed

- Updated Chapter V navigation, handbook index, and API roadmap to mark service virtualization published and identify contract evolution and consumer-driven compatibility as the next guide.
- Added Chapter V pagination, filtering, sorting, and query-semantics guide to chapter navigation and handbook index; updated the API and reliability roadmap to mark this milestone published and retain Chapter V technical review as the next milestone.
- Added Chapter V asynchronous API, queue, and eventual-consistency guide to chapter navigation and handbook index; updated the API and reliability roadmap to mark this milestone published and identify pagination/query semantics as the next topic.
- Added Chapter V data integrity, transaction, concurrency, and idempotency guide to chapter navigation and handbook index; updated the API and reliability roadmap to mark this milestone published.
- Added Chapter V authentication, authorization, and tenant-isolation guide to chapter navigation and handbook index; updated the API and reliability roadmap to mark this milestone published.
- Fixed Chapter VII heading spacing so the planned-coverage section is separated from the preceding guide list, addressing the Markdown heading-spacing failure observed in documentation workflow run 30; its local-link check had passed.
- Updated Chapter VII navigation, handbook index, and roadmap to reflect the first published fictional investigation case study.
- Upgraded and pinned the documentation workflow actions to Node.js 24-based action releases while retaining Node.js 22 for the Markdown tool. Local-link checks now run independently of Markdown lint failures after a successful checkout and documented the matching local validation commands.
- Updated the main README, architecture status, and roadmap to reflect the current published content and remaining milestones.

### Fixed

- Added the required final newline to the Chapter VII duplicate-record retry case study after workflow run 31 reported MD047; its local-link check had passed.
- Restored a missing blank line before the mobile chapter's planned-coverage list, resolving MD022 and MD032 in workflow run 23.
- Added the missing blank line before the Chapter VII planned-coverage heading after workflow run 30 failed the Markdown check; local-link validation had passed.
