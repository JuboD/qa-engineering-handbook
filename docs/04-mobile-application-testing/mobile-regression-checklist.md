# Mobile regression checklist

**Audience:** Mobile QA engineers and release owners verifying an iOS or Android release candidate.

This checklist is a reusable starting point for risk-based regression. It is not a claim that all items apply to every app or that a completed checklist guarantees a safe release. Document the product-specific expected behavior and environment for each selected check.

## Release context

| Field | Record |
| --- | --- |
| Candidate | Version, build, distribution channel, commit or release identifier |
| Baseline | Most recent validated release and known defects |
| Environment | Backend, configuration, feature flags, OS, device, physical or virtual |
| Scope | Changed areas, critical journeys, supported upgrade paths |
| Test data | Synthetic accounts, roles, records, and cleanup plan |
| Ownership | Tester, release owner, and escalation contact |

Before testing, identify dependent services and feature flags that change behavior independently of the client build. Preserve proof of the actual tested configuration.

## Prioritize the coverage

- Smoke: launch, critical authentication or guest flow, core transaction, durable result, and a safe exit.
- Targeted regression: changed components and their direct and indirect dependencies.
- Extended regression: supported configuration boundaries, lifecycle events, upgrade paths, account isolation, and other high-impact risks.
- Production verification: use approved non-destructive checks with synthetic or explicitly authorized data; avoid manipulating real customer data.

Execute the release-critical smoke checks on the candidate and expand according to change risk. Include a known baseline when diagnosing whether an observation is a regression. Use the same test data and controlled conditions for comparisons.

## Installation, update, and launch

- [ ] Fresh installation and required initial setup.
- [ ] Supported update from a realistic previous release with existing data.
- [ ] First launch, repeated launch, and offline launch per product contract.
- [ ] Persistent records, settings, drafts, and pending operations survive required migration.
- [ ] Unsupported or failed update has a documented recovery path.

## Identity, navigation, and core workflows

- [ ] Sign in, sign out, session expiration, and account switching.
- [ ] Access controls for restricted records, features, and routes.
- [ ] Critical creation, viewing, editing, and deletion flows where applicable.
- [ ] Back navigation, tab changes, repeated taps, and external links.
- [ ] Empty, loading, success, validation, and failure states.
- [ ] Durable outcome and absence of duplicated side effects after retry.

## Platform and lifecycle

- [ ] Background and foreground while idle and mid-operation.
- [ ] Process recreation or termination followed by supported recovery.
- [ ] Permission grant, denial, revocation, and unavailable capability.
- [ ] Relevant system interruptions, rotation, resizing, and accessibility settings.
- [ ] Push registration, receipt, notification selection, and authorized destination.
- [ ] Account changes do not expose prior-account data or notification content.

## Network and data integrity

- [ ] Slow or absent connectivity and connection recovery.
- [ ] Network change while loading, writing, or uploading data.
- [ ] Timeout, retry, cancellation, and repeated user actions.
- [ ] Server rejection does not appear as local success.
- [ ] Local and remote state converge according to the synchronization contract.
- [ ] Error messages guide recovery without leaking sensitive details.

## Compatibility and quality

- [ ] Minimum supported OS and relevant current OS configuration.
- [ ] Representative small and large windows and supported device types.
- [ ] Real hardware for camera, audio, sensors, or other dependent features.
- [ ] Relevant locale, larger text, contrast, and assistive navigation.
- [ ] No unacceptable startup, responsiveness, memory, or stability regression against agreed baselines.

## Execution worksheet

Use one row for each independently reportable test and configuration. Suggested statuses: Pass, Fail, Blocked, Not run, and Not applicable. Record why a check is not applicable; do not treat a blocked or unexecuted test as a pass.

| ID | Priority | Configuration | Expected outcome | Status | Evidence or issue |
| --- | --- | --- | --- | --- | --- |
| MR-01 | Critical | Define device, OS, and build | App starts and core flow succeeds | Not run | — |
| MR-02 | High | Define source and target build | Required data persists through update | Not run | — |
| MR-03 | High | Define window and state | Interrupted workflow recovers per contract | Not run | — |

Report counts separately by status and explain whether critical coverage is complete. If calculating an execution pass rate, define its denominator explicitly; for example, passes divided by passed plus failed executions excludes blocked and unexecuted cases. Report those exclusions alongside the rate, because a high pass rate can conceal missing coverage.

## Fictional worked example: release candidate with an upload change

A fictional document-sharing app changes media compression before upload. Its release contract requires one visible document per intentional confirmed upload, recoverable pending drafts, and no successful status before service confirmation.

| Risk | Regression check | Evidence |
| --- | --- | --- |
| Data corruption | Upload representative valid and boundary-size files | Retrievable document matches defined integrity criteria |
| Duplicate operation | Interrupt network after submission and retry | One logical document, verified using test fixture identity |
| Lifecycle loss | Background app during compression and return | Draft or progress state matches recovery contract |
| Resource pressure | Exercise large supported file on lower-resource physical device | No unexplained termination; supported error path works |
| Upgrade compatibility | Update with a pending draft created on the baseline | Draft remains usable and does not upload unexpectedly |

If one of these checks is blocked, document the missing evidence, affected configurations, remaining risk, and release decision owner instead of reporting a blanket pass.

## Release decision and follow-up

- Record open defects, affected journeys, reproducibility, severity rationale, and available mitigations.
- Identify skipped critical configurations and whether testing can continue on alternative environments.
- Confirm release criteria are met or document an explicit exception approved by the designated owner.
- Record the actual candidate verified, evidence locations, and remaining production monitoring.
- Convert meaningful escaped defects and repeated failure patterns into targeted regression checks.

A release recommendation communicates the available evidence and residual risk. It is not a guarantee of defect-free software.

## Related guides

- [Risk-based testing](../01-quality-engineering-foundations/risk-based-testing.md)
- [Risk assessment worksheet](../01-quality-engineering-foundations/risk-assessment-worksheet.md)
- [Installation, updates, and data migration](installation-updates-and-migration.md)
- [Push notification testing](push-notification-testing.md)
- [Device compatibility testing](device-compatibility-testing.md)
- [Web regression checklist](../03-web-application-testing/web-regression-checklist.md)
