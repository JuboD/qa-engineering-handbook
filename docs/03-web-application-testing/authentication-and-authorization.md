# Authentication and authorization testing

**Audience:** QA engineers validating web identity and access control. **Prerequisites:** an authorized test environment, synthetic accounts, and an agreed access policy.

Authentication establishes identity; authorization determines whether that identity may perform an operation on a resource. A successful login does not imply permission to access every resource. Evaluate access decisions at the authoritative service, not merely the visibility of browser controls.

## Establish the test basis

Document identity providers, supported authentication factors, account states, role assignments, resource ownership, tenant boundaries, and the expected behavior of rejected operations. Identify which operations require recent authentication. Use isolated browser profiles for different identities and avoid real customer data.

## Fictional example: document workspace

A workspace supports private drafts, published documents, and two tenants. Editors may update their own drafts; reviewers may read drafts in their assigned tenant but cannot edit them. Published documents are readable by authenticated members of their tenant. Guests cannot read these resources. All unlisted permissions are denied.

| Identity | Own draft read | Own draft edit | Other draft read | Published same tenant | Other tenant |
| --- | --- | --- | --- | --- | --- |
| Guest | Deny | Deny | Deny | Deny | Deny |
| Editor | Allow | Allow | Deny | Allow | Deny |
| Reviewer | Not applicable | Deny | Allow | Allow | Deny |

For reviewers, use a draft owned by an editor in the assigned tenant. For guests, ownership labels refer to the fixture rather than a guest-owned resource. The table is illustrative, not a universal access model.

## Functional test design

| ID | Scenario | Expected evidence |
| --- | --- | --- |
| AU-01 | Valid credentials for an active synthetic account | Correct identity and authorized landing state |
| AU-02 | Invalid credentials | No authenticated session; approved error behavior |
| AU-03 | Disabled account | No new authenticated session |
| AU-04 | Required second factor not completed | Protected resources remain unavailable |
| AU-05 | Editor reads and updates own draft | Correct document and one intended persisted change |
| AU-06 | Editor requests another editor's private draft | Denial without disclosure |
| AU-07 | Reviewer attempts to update an assigned draft | Denial; document unchanged |
| AU-08 | Member requests a fixture in another tenant | Denial; no cross-tenant data or mutation |
| AU-09 | Role removed during an active session | Access follows the documented revocation deadline |
| AU-10 | Authentication service unavailable | No unintended authenticated state; recoverable UI |

Run authorized access checks against both the UI and the corresponding service operation using the same synthetic identity. Verify denied responses do not include restricted document fields and denied writes do not alter authoritative state. An absent button is not an authorization oracle.

## Response semantics

For an HTTP API, RFC 9110 defines 401 for a request lacking valid authentication credentials and 403 for a request the server understands but refuses. A server may use 404 to avoid revealing a forbidden resource's existence. A browser navigation may instead redirect to sign-in. Verify the agreed interface contract rather than imposing one status code on every flow.

Distinguish a network failure from a deliberate access denial. Check the response body, redirect destination, authenticated identity, and resulting state. A successful transport response alone does not establish that the intended action succeeded.

## Investigation example

Suppose a reviewer sees an edit button after a role change. This is an observation, not proof of unauthorized writes. Establish the current policy and effective time, then compare the browser's displayed role, service authorization decision, and persisted document version.

Possible explanations include stale client permissions, delayed role propagation, incorrect policy evaluation, or an outdated test fixture. A confirmed authorization defect requires evidence that the authoritative decision violates the agreed policy. A stale button can independently be a usability defect even if the service correctly rejects the operation.

## Regression checklist

- [ ] Positive and negative identity states are covered.
- [ ] Resource ownership, role, action, and tenant are independently varied.
- [ ] Denied operations have no prohibited disclosure or mutation.
- [ ] Role changes and authentication interruptions are covered.
- [ ] Evidence excludes credentials, cookies, tokens, and personal data.
- [ ] Synthetic fixtures and temporary role changes are cleaned up.

## Related topics

- [Session lifecycle testing](session-lifecycle-testing.md)
- [Decision tables](../02-test-design-techniques/decision-tables.md)

## References

- [OWASP Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
- [RFC 9110, HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html), sections 15.5.2, 15.5.4, and 15.5.5.
