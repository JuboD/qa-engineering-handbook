# Session lifecycle testing

**Audience:** QA engineers investigating browser session behavior. **Prerequisites:** synthetic accounts, an authorized environment, and a documented session policy.

A browser can display authenticated UI even when the service no longer accepts its session. Test browser state, credential lifecycle, and authoritative access independently. Session identifiers, access tokens, and refresh tokens may have different lifetimes and revocation mechanisms.

## Define the contract

Record the session creation and renewal rules, idle and absolute limits, logout scope, role-change behavior, and any permitted token revocation delay. Identify whether background requests count as activity and whether separate browser profiles represent independent sessions.

For cookie-based sessions, inspect the intended cookie scope and attributes without recording values. Secure limits transmission to secure channels under normal browser rules; HttpOnly restricts script access but does not prevent cookies accompanying script-initiated requests. SameSite behavior depends on the selected policy and request context. These controls complement, rather than replace, server-side access decisions.

## Fictional example: workspace session

Assume a server-managed session has a 15-minute idle limit and a 60-minute absolute limit. Only successful authorized business requests renew the idle deadline; background polling does not. Logout terminates the current logical session across tabs sharing it, but does not terminate independently authenticated browser profiles. These durations and rules are illustrative, not recommendations for all products.

The server rejects requests at or after either deadline. A test clock advances in whole seconds. Each scenario starts with a fresh session unless otherwise stated.

| ID | Condition | Expected result |
| --- | --- | --- |
| SL-01 | Login succeeds | New authenticated session; pre-login identity not retained as authenticated |
| SL-02 | First business request at 899 seconds | Accepted; idle deadline renewed |
| SL-03 | First business request at 900 seconds | Rejected; session expired |
| SL-04 | First business request at 901 seconds | Rejected; session expired |
| SL-05 | Business requests at 600-second intervals through 3000 seconds, then at 3599 | Accepted; absolute limit unchanged |
| SL-06 | Same activity through 3000 seconds, then request at 3600 | Rejected at absolute deadline |
| SL-07 | Background polling only, then business request at 900 seconds | Rejected under this policy |
| SL-08 | Logout in tab A; protected request in tab B after logout confirmation | Rejected; UI reconciles to signed-out state |
| SL-09 | Logout in profile A; protected request in independently signed-in profile B | Accepted if B remains valid |
| SL-10 | Restore protected page using browser history after logout | No newly authorized protected data; sensitive UI handled according to policy |
| SL-11 | Pending refresh completes after logout | Must not recreate the terminated session |
| SL-12 | Browser closed and reopened before expiry | Behavior follows persistence policy; server deadlines still apply |

Use a controlled server clock or a test configuration with short durations. Changing the workstation clock alone is not evidence of server timeout behavior. Reset fixtures between boundary cases because an accepted request can alter the idle deadline.

## Logout and asynchronous recovery

For a token-based implementation, distinguish local credential removal from server-side revocation. Verify the documented behavior for refresh credentials and previously issued access credentials; do not assume that deleting browser storage instantly invalidates every issued token.

To test a race, hold a renewal response in a controlled test environment, complete logout, then release the response. Verify the browser does not restore authenticated state and the service does not authorize operations beyond the documented termination policy. Record operation correlation identifiers rather than credential values.

Multi-tab UI synchronization may use browser messaging, storage events, or a subsequent service response. Test the observable contract without assuming a particular mechanism. Browser closure and unload events are not dependable substitutes for server-enforced expiry.

## Evidence and diagnosis

Record server time, elapsed time, synthetic account alias, browser profile, tab identity, request correlation ID, response category, and displayed state. Redact authorization headers, cookie values, query secrets, and sensitive response fields before sharing any trace.

If tab B remains visibly signed in after logout in tab A, compare the result of an authorized test request with the rendered state. A rejected request suggests stale presentation; an accepted request beyond the required revocation deadline suggests a server-side policy violation. Neither observation alone identifies the implementation root cause.

Potential mechanisms include delayed state propagation, renewal ordering, stale cached views, or incorrect session invalidation. Use controlled event ordering and server evidence to distinguish them.

## Regression checklist

- [ ] Idle and absolute deadlines are tested independently at adjacent values.
- [ ] Background activity follows the documented renewal policy.
- [ ] Login and privilege changes follow session rotation requirements.
- [ ] Logout scope is tested across tabs and independent profiles.
- [ ] Delayed renewal and history restoration do not resurrect terminated access.
- [ ] Cookie attributes and persistence match the approved policy.
- [ ] Evidence is sanitized and test sessions are revoked during cleanup.

## Related topics

- [Authentication and authorization](authentication-and-authorization.md)
- [Navigation and history](navigation-and-history.md)
- [State transition testing](../02-test-design-techniques/state-transition-testing.md)

## References

- [OWASP Session Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html)
- [RFC 6265, HTTP State Management Mechanism](https://www.rfc-editor.org/rfc/rfc6265.html), sections 4.1.2 and 8.
