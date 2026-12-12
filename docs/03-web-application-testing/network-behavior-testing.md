# Network behavior testing

**Audience:** Web QA engineers. **Prerequisites:** browser developer tools and an authorized test environment with controllable responses.

Network testing connects user actions to request initiation, response handling, and authoritative state. Establish the product's timeout, retry, cancellation, and recovery contracts before asserting outcomes.

## Distinguish failure layers

| Observation | Evidence to collect |
| --- | --- |
| No request visible | Event handling, request initiation, worker interception |
| Connection failure | Browser error, controlled network condition, service reachability |
| HTTP error response | Status, sanitized response body, correlation ID |
| Successful HTTP response with incorrect UI | Payload, parsing, state transition, rendering |
| Request canceled or timed out | Client cancellation, service receipt, authoritative state |
| Cross-origin request blocked | Origin, preflight where applicable, response policy, console |

Fetch can resolve with an HTTP error response; application code must evaluate its status. A rejected fetch is not proof that the server never processed a request. Cross-origin browser restrictions can prevent script access to a response even when a server received a request. See the Fetch Standard and RFC 9110.

## Fictional scenario: saving a reading-list item

Assume a signed-in user saves an article. The service accepts a logical operation identifier and deduplicates retries of that same operation within a documented retention window. The UI distinguishes pending, confirmed, failed, and unconfirmed outcomes. These are example product requirements, not general HTTP guarantees.

| ID | Controlled condition | Expected outcome |
| --- | --- | --- |
| NET-01 | Normal response | One confirmed item; pending indicator clears |
| NET-02 | Delayed response within timeout | Pending remains accurate; no duplicate submission |
| NET-03 | Connection fails before service receipt | Recoverable state; no committed item |
| NET-04 | Service commits but response is lost | Unconfirmed state until reconciliation; one item |
| NET-05 | Retry NET-04 with same operation ID within retention window | Same logical result; no duplicate item |
| NET-06 | Service returns validation error | Explain rejection; preserve prior state |
| NET-07 | Service returns temporary unavailability | Contract-defined retry or recovery; no endless request loop |
| NET-08 | Navigate away while request is pending | No obsolete response overwrites unrelated view |
| NET-09 | Restore connection after offline attempt | Reconcile or retry according to documented policy |
| NET-10 | Account changes before response arrives | Old account response cannot populate new account view |

Use synthetic accounts and reset state before each case. For NET-03 and NET-04, control the failure point at the service or test double and verify the actual write count. Browser offline emulation alone cannot establish where a write stopped.

## Retry and ordering

HTTP method idempotency concerns intended server effects, not identical responses. Do not assume a POST is safe to retry after an ambiguous failure. Verify the application's deduplication scope, retention, payload matching, and behavior after expiration. For concurrent reads, deliberately complete an earlier request after a later one and assert the correct view identity.

Record attempt limits and delay policies. If the service sends a retry instruction, evaluate it against the application contract rather than assuming every error should be retried. Use a controlled clock or scheduler where possible.

## Investigation procedure

1. Record build, browser, OS, account fixture, network profile, and initial state.
2. Establish a successful baseline with the same data.
3. Introduce one controlled failure and preserve request order and correlation IDs.
4. Compare the client observation with authorized service records.
5. Restore connectivity and verify recovery, including duplicate effects and pending indicators.
6. Repeat the smallest failing sequence and add a deterministic regression case.

A duplicate item may originate in repeated submission, retry deduplication, server persistence, or client merging. Treat each as a hypothesis until evidence distinguishes it. Sanitize network exports before sharing; headers, URLs, and bodies can contain credentials and personal data.

## Checklist

- [ ] Transport, HTTP, and business outcomes are distinguished.
- [ ] Slow, interrupted, and reordered responses receive coverage.
- [ ] Ambiguous writes are reconciled against authoritative state.
- [ ] Retry limits and operation identity are tested.
- [ ] Offline recovery and account changes preserve isolation.
- [ ] Diagnostic evidence is sanitized and reproducible.

## Related topics

- [Form validation and submission](form-validation-and-submission.md)
- [Session lifecycle testing](session-lifecycle-testing.md)
- [HTTP caching and offline behavior](http-caching-and-offline-behavior.md)

## References

- [RFC 9110, HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html), especially sections 9.2.2, 10.2.3, and 15.
- [WHATWG Fetch Standard](https://fetch.spec.whatwg.org/), sections on CORS and Fetch API.
