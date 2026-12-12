# HTTP caching and offline behavior

**Audience:** Web QA engineers testing freshness, deployment consistency, and offline recovery. **Prerequisites:** an authorized environment with controllable resource versions and cache policy.

## Identify the storage layer

| Layer | Diagnostic evidence |
| --- | --- |
| Browser HTTP cache | Network panel, request and response headers |
| Shared HTTP cache or CDN | Cache status if exposed, Age, origin logs |
| Service worker and Cache Storage | Active controller, worker version, cache entries |
| Application memory or persistent state | State snapshots, account and resource identity |
| Back-forward cache | Navigation lifecycle and restored document |

These layers are not interchangeable. Disabling the browser HTTP cache does not necessarily bypass a service worker or application storage. A restored document may not issue the same requests as a fresh navigation.

## HTTP cache policy

RFC 9111 distinguishes storage, freshness, and validation. Common response directives have different purposes:

| Directive | Testing implication |
| --- | --- |
| max-age | Check freshness against calculated age |
| no-cache | Stored response requires successful validation before reuse |
| no-store | Check that HTTP caches do not store the response |
| private | Prevent shared-cache storage of the response |
| must-revalidate | Once stale, require successful validation before reuse |

These are simplified descriptions of unqualified response directives. A cache policy does not guarantee storage, and no-store is not a general deletion or privacy mechanism. Test application storage separately.

Validators such as ETag support conditional requests. An unchanged representation can produce a 304 response; the cache uses its stored representation with updated metadata as applicable. The browser's application-facing response need not expose the wire-level 304. Vary identifies request fields used to distinguish stored response variants.

## Fictional scenario: versioned public catalog

A test origin serves a public catalog with Cache-Control: max-age=60, must-revalidate and an ETag for each version. Assume a cacheable GET, an eligible stored response, no overriding request directive, and no eviction. Use a controlled clock and origin logs. The application displays the catalog version in a test-only diagnostic field.

| ID | Condition | Expected evidence |
| --- | --- | --- |
| CACHE-01 | Empty cache | Origin supplies version A and validator |
| CACHE-02 | Calculated age 59 seconds | Stored A eligible for fresh reuse |
| CACHE-03 | Calculated age 60 seconds | A is stale; validate before reuse |
| CACHE-04 | Stale A, origin unchanged | Conditional validation can return 304; A remains visible |
| CACHE-05 | Stale A, origin now B | Validation returns B with new validator |
| CACHE-06 | Stale A, origin unavailable | No stale HTTP reuse under must-revalidate |
| CACHE-07 | Language variants with Vary: Accept-Language | Correct representation for each request language |
| CACHE-08 | Personalized response marked no-store | No HTTP cache storage; separately inspect app storage |

Freshness is determined using calculated response age, not simply elapsed time since a tester opened the page. A fresh response may still be revalidated or evicted. The examples assert eligibility and required behavior, not a guarantee of cache hits.

### Boundary model

For the simplified example, the freshness lifetime is 60 seconds. The following table excludes other cache constraints.

| Calculated age (seconds) | Fresh |
| --- | --- |
| 0 | Yes |
| 59 | Yes |
| 60 | No |
| 61 | No |

The comparison is strict: age must be less than freshness lifetime. Use the full RFC age calculation when testing actual intermediaries.

## Service worker and offline scenarios

A service worker can handle fetch events and use Cache Storage according to application code. Cache Storage is distinct from HTTP caching; HTTP freshness directives do not automatically implement an application's offline expiration policy.

Assume a fictional reading app permits offline access to previously downloaded public articles, labels offline content, and never displays a previous account's private drafts after account switching.

| ID | Setup and action | Expected result |
| --- | --- | --- |
| SW-01 | First visit offline with empty storage | Clear unavailable state; no endless loading |
| SW-02 | Warm public article, then offline | Previously downloaded article with offline indication |
| SW-03 | Reconnect after origin update | Refresh according to documented policy |
| SW-04 | Deploy new worker while old tab remains open | Supported update flow; compatible resources |
| SW-05 | Switch accounts with warm private state | No previous-account drafts visible |
| SW-06 | Remove site data in dedicated test profile | Clean initialization on next supported visit |

Inspect installing, waiting, and active worker states and the controller of each tab. A newly installed worker need not immediately control an existing page. Test the actual update strategy, including mixed-version assets and failed installation. Use dedicated profiles so cleanup does not affect personal data.

## Investigation and regression

When outdated content appears, record resource version, request URL, response headers, calculated age where available, worker/controller identity, and application state. Compare a normal profile with a clean test profile, then isolate one storage layer at a time. A hard reload that fixes the symptom is not proof of an HTTP cache defect.

For suspected account leakage, use synthetic accounts and compare the authoritative access decision with every client storage layer. Preserve sanitized evidence and prioritize isolation failures by impact. Regression should include cold and warm states, freshness boundaries, deployment transitions, and account switching.

## Checklist

- [ ] HTTP cache policy and application offline policy are documented separately.
- [ ] Freshness boundaries and changed/unchanged validators are covered.
- [ ] Variant and account isolation are tested.
- [ ] Worker lifecycle and mixed-version deployments are covered.
- [ ] Offline and reconnect behavior is observable and recoverable.
- [ ] Cache bypass and cleanup are scoped to dedicated test environments.

## Related topics

- [Network behavior testing](network-behavior-testing.md)
- [Navigation and history](navigation-and-history.md)
- [Session lifecycle testing](session-lifecycle-testing.md)

## References

- [RFC 9111, HTTP Caching](https://www.rfc-editor.org/rfc/rfc9111.html), sections 3–5.
- [RFC 9110, HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html), sections 8.8, 13, and 15.4.5.
- [Service Workers editor's draft](https://w3c.github.io/ServiceWorker/), lifecycle, fetch events, and Cache Storage; work in progress, consulted 2026-12-12.
