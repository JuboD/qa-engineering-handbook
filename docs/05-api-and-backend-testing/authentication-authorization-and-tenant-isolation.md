# Authentication, authorization, and tenant-isolation testing

## Purpose

Test three distinct security questions: authentication establishes the caller's identity; authorization decides whether that principal may perform an action on a resource; tenant isolation enforces boundaries between customer or organizational data scopes. A successful login does not prove access control is correct.

## Scope and safety

Use an approved non-production environment, synthetic identities, and synthetic records. Obtain explicit authorization for security testing. Do not enumerate real users, access customer data, or test production boundaries without an approved plan. All examples here are fictional.

## 1. Establish the access model

Before designing tests, obtain the authoritative policy and API contract. Record:

- Principal types and authentication mechanisms.
- Roles, attributes, resource ownership, and tenant association.
- Actions such as read, create, update, delete, export, and administer.
- Explicit deny rules and state-dependent permissions.
- Credential expiry, revocation, renewal, and rotation behavior.

Build an access matrix rather than inferring permissions from the user interface.

| Principal | Resource | Action | Expected decision | Rationale |
|---|---|---|---|---|
| Anonymous | Synthetic invoice | Read | Deny | No authenticated identity |
| Tenant A member | Tenant A invoice | Read | Allow if policy grants it | Same tenant and permitted action |
| Tenant A member | Tenant B invoice | Read | Deny | Cross-tenant boundary |
| Tenant A viewer | Tenant A invoice | Update | Deny | Role lacks update permission |
| Tenant A administrator | Tenant A invoice | Update | Allow if policy grants it | Authorized role |
| Expired principal | Tenant A invoice | Read | Deny or documented re-authentication | Credential is no longer valid |

These are illustrative policy decisions, not universal HTTP status requirements. Define exact response semantics from the system contract.

## 2. Authentication coverage

Exercise the credential boundary and lifecycle:

- Missing, malformed, expired, revoked, or incorrectly signed credentials.
- Unsupported authentication schemes.
- Invalid issuer, audience, or token purpose where applicable.
- Session renewal and logout invalidation.
- Credential rotation and key rollover.
- Consistent enforcement across equivalent routes and supported methods.

For each negative case, assert that protected data is not returned and protected state is not changed. Avoid storing bearer tokens, cookies, passwords, or secrets in test evidence.

## 3. Authorization coverage

Test both permitted and prohibited decisions for each relevant principal, action, and resource:

- Role-based permissions for each role/action combination.
- Attribute-based rules such as ownership or resource state.
- Function-level restrictions on administrative operations.
- Object-level access when a resource identifier is supplied.
- Field-level restrictions on sensitive properties.
- State-dependent permissions and explicit-deny precedence.

For object-level testing, create two synthetic principals and two known fixture records. Authenticate as principal A and request principal B's fixture. Verify denial, no disclosure, and no mutation. This is an authorized test of known fixtures, not identifier guessing.

## 4. Tenant-isolation coverage

Treat tenant isolation as a data-boundary invariant. A principal scoped to tenant A must not gain tenant B data through an alternate route unless an explicit cross-tenant permission exists.

| Surface | Test idea |
|---|---|
| Direct lookup | Request a known fixture owned by another tenant |
| List and search | Confirm results contain only authorized tenant records |
| Filtering | Change or omit client tenant filters; server policy remains authoritative |
| Create | Submit a foreign tenant identifier |
| Update | Attempt to change a record's tenant association |
| Export and reports | Confirm generated output respects tenant scope |
| Nested resources | Verify parent and child ownership |
| Background jobs | Confirm queued work retains trusted tenant context |
| Cache | Ensure cache reuse cannot cross tenant boundaries |
| Bulk operations | Verify authorization for every item |

A client-supplied tenant identifier is not proof of authority. The service must derive or validate scope using trusted identity and policy context.

## 5. Synthetic fixtures and assertions

Prepare deterministic fixtures: Tenant A and Tenant B, a member and administrator in each, a read-only principal, and at least one clearly marked synthetic record per tenant. Add expired or revoked credentials where supported.

For each negative case, verify:

1. The decision matches documented policy.
2. Response body and headers do not expose protected information.
3. Persistent state remains unchanged.
4. No unauthorized event, notification, or export is produced.
5. Audit evidence records the decision without logging credentials or sensitive payloads.

Prefer isolated test tenants or resettable fixtures. Record cleanup steps and avoid shared mutable records.

## 6. Fictional investigation example

A document API exposes a read operation for a document identifier. Tenant A's member is permitted to read Tenant A documents. A known synthetic fixture belongs to Tenant B.

**Hypothesis:** the read operation checks authentication but omits object-level tenant authorization.

**Controlled experiment:**

1. Authenticate as the synthetic Tenant A member.
2. Read the Tenant A fixture to establish the positive baseline.
3. Request the known Tenant B fixture identifier.
4. Inspect status, response body, headers, and service-side audit evidence.
5. Confirm no protected data or related side effect is exposed.
6. Repeat against list, search, export, and nested-resource routes where applicable.

A single unexpected response does not establish root cause. Confirm only after reproducing the behavior, ruling out fixture or policy configuration errors, and demonstrating unauthorized disclosure or action. If denied with no side effect, record a pass for that exercised path; do not claim the entire service is tenant-safe.

## 7. Regression matrix

| ID | Scenario | Expected result |
|---|---|---|
| AUTH-01 | Missing credential on protected route | Denied; no protected data |
| AUTH-02 | Expired or revoked credential | Denied or documented re-authentication |
| AUTHZ-01 | Valid principal with prohibited role | Denied; no mutation |
| AUTHZ-02 | Authorized role performs permitted action | Allowed and auditable |
| AUTHZ-03 | Principal accesses another owner's object | Denied; no disclosure |
| TEN-01 | Tenant A requests Tenant B object | Denied; no disclosure |
| TEN-02 | Tenant A list/search includes Tenant B marker | Must not occur |
| TEN-03 | Client submits another tenant identifier on create | Rejected or safely bound to authorized tenant |
| TEN-04 | Update attempts to move object across tenants | Denied unless explicitly supported |
| TEN-05 | Export or background job crosses tenant boundary | Must not occur |
| CACHE-01 | Cache key reused across tenant contexts | Tenant isolation preserved |

Adapt this matrix to actual routes and architecture. Document why a scenario is not applicable rather than silently omitting it.

## 8. Reusable test record

| Field | Value |
|---|---|
| Test ID | |
| Environment and build | |
| Synthetic principal and role | |
| Tenant context | |
| Resource fixture | |
| Action and route | |
| Policy rule and expected decision | |
| Credential state (never token value) | |
| Preconditions | |
| Redacted request evidence and correlation ID | |
| Actual result | |
| Side-effect verification | |
| Finding status: hypothesis / reproduced / confirmed / not reproduced | |
| Cleanup | |
| Related regression tests | |

## 9. Review checklist

- [ ] Authentication, authorization, and tenant isolation are treated separately.
- [ ] Expected decisions come from documented policy.
- [ ] Positive and negative cases cover relevant roles and actions.
- [ ] Object-, function-, and field-level access are considered.
- [ ] Tenant boundaries are checked across applicable reads, writes, exports, caches, and asynchronous work.
- [ ] Negative tests verify absence of disclosure and side effects.
- [ ] Fixtures are synthetic, isolated, and repeatable.
- [ ] Evidence is redacted; credentials and secrets are never stored.
- [ ] Hypotheses are distinguished from confirmed findings.
- [ ] Cleanup and regression ownership are recorded.

## References

- [OWASP Application Security Verification Standard](https://owasp.org/www-project-application-security-verification-standard/)
- [OWASP API Security Top 10 — 2023](https://owasp.org/API-Security/editions/2023/en/)
- [OWASP Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
- [RFC 9110 — HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110)

Use the versions adopted by the project and record them in the test plan. These references inform test design; they do not replace the application's authorization contract.
