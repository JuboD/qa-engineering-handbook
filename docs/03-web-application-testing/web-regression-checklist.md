# Web regression checklist

**Audience:** QA engineers and release reviewers. This reusable checklist supports risk-based regression; it is not a substitute for product-specific requirements or a complete accessibility or security assessment.

## Execution record

| Field | Value |
| --- | --- |
| Build and deployment identifier | |
| Environment and feature flags | |
| Browser, OS, device, and viewport matrix | |
| Synthetic account roles and data fixtures | |
| Changed components and dependencies | |
| Known risks and exclusions | |
| Evidence location and reviewer | |

Use one execution record per release candidate. Reset fixtures between destructive tests and retain only authorized, sanitized evidence.

## Coverage selection

Prioritize changed components, shared dependencies, critical user journeys, historical defects, and recovery paths. Use the [risk assessment worksheet](../01-quality-engineering-foundations/risk-assessment-worksheet.md) to document why coverage is included or deferred.

| ID | Check | Expected outcome |
| --- | --- | --- |
| WEB-01 | Open supported direct routes and reload | Correct route, content, and access decision |
| WEB-02 | Traverse back and forward after edits | Contract-defined restoration without stale state |
| WEB-03 | Exercise supported viewport and browser combinations | Required content and controls remain usable |
| WEB-04 | Submit valid, invalid, and boundary form values | Correct validation and authoritative state |
| WEB-05 | Repeat a submission while pending | Contract-defined logical operation count |
| WEB-06 | Sign in and exercise role and ownership boundaries | Access granted only as authorized |
| WEB-07 | Expire or revoke a session and revisit protected content | Access and visible state follow the session contract |
| WEB-08 | Interrupt a request before and after possible commit | Recover or reconcile without misleading success or failure |
| WEB-09 | Deliver responses in a different order | Obsolete responses do not overwrite current state |
| WEB-10 | Revalidate cached resources after a deployment | Compatible assets and contract-defined freshness |
| WEB-11 | Switch accounts after using cached or offline content | No unauthorized data exposure |
| WEB-12 | Complete critical tasks with keyboard and assistive technology | Applicable accessibility requirements met |
| WEB-13 | Repeat a previously fixed defect scenario | Original failure absent and neighboring behavior intact |
| WEB-14 | Review errors and diagnostics | Actionable messages and sanitized evidence |

## Detailed guides

- [Responsive layout testing](responsive-layout-testing.md)
- [Form validation and submission](form-validation-and-submission.md)
- [Browser compatibility testing](browser-compatibility-testing.md)
- [Navigation and history](navigation-and-history.md)
- [Authentication and authorization](authentication-and-authorization.md)
- [Session lifecycle testing](session-lifecycle-testing.md)
- [Network behavior testing](network-behavior-testing.md)
- [HTTP caching and offline behavior](http-caching-and-offline-behavior.md)
- [Accessibility testing](accessibility-testing.md)

## Fictional release example

A profile editor changes its save endpoint and introduces a new modal. Prioritize WEB-04, WEB-05, WEB-06, WEB-08, WEB-09, and WEB-12. Add WEB-07 if the endpoint changes session handling, and WEB-10 if the deployment changes cached assets. Retain a basic navigation and compatibility smoke check because the editor is shared across routes.

For an ambiguous save, independently read the authoritative profile after the specified consistency interval. Do not retry a write merely because the UI timed out. Determine whether the contract permits safe retries and whether the first operation committed.

## Record results

Use one row per case and environment combination. The following is a blank template, not executed test data.

| Case ID | Environment | Result | Evidence or defect | Residual risk |
| --- | --- | --- | --- | --- |
| WEB- | | Not run | | |

Use explicit result categories: pass, fail, blocked, not run, or not applicable. Record the reason for exclusions and blockers. If reporting pass rate, define its denominator and report blocked and unexecuted coverage separately. Do not interpret a high pass rate as low release risk.

## Release review

- [ ] Critical changed journeys have evidence from the intended build.
- [ ] Relevant negative, boundary, state, and recovery tests are included.
- [ ] Failures have reproducible evidence and impact assessment.
- [ ] Blocked and deferred coverage has an explicit risk owner.
- [ ] Known defects and rollback or mitigation options are communicated.
- [ ] Release decisions reflect residual risk rather than test counts alone.

Return to the [Chapter III index](README.md).
