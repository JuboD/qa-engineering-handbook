# Navigation, routing, and browser history

**Audience:** Web QA engineers testing multi-page and single-page applications. **Prerequisites:** documented route contracts and synthetic test data.

Navigation changes the user's location or application view. A client-side router may update the URL without loading a new document. Test the URL, rendered content, history behavior, and authoritative data together rather than treating a route change as proof of success.

## Browser mechanisms

The History API distinguishes adding an entry with `pushState()` from updating the current entry with `replaceState()`. Neither call directly dispatches a `popstate` event. History traversal can dispatch that event when applicable. A browser can also restore an existing document from its back-forward cache (BFCache), rather than reconstructing it from a new network response.

A `pageshow` event with `persisted` set to true is evidence of a persisted document restoration. Do not assume every back navigation uses BFCache, or that BFCache and HTTP caching are the same mechanism.

## Fictional example: catalog routing

Assume a catalog has a list route, a detail route, and a filter encoded in the URL. Opening a detail creates a history entry; changing a filter replaces the current list entry. Back navigation restores the previous list filter. A deleted item shows a defined not-found view. These are product-specific assumptions.

| ID | Sequence | Expected outcome |
| --- | --- | --- |
| NAV-01 | Open list, set filter, open item, go back | List and filter restored |
| NAV-02 | Continue from NAV-01, go forward | Correct item detail |
| NAV-03 | Open a valid detail URL in a fresh tab | Correct detail without prior list state |
| NAV-04 | Reload a filtered list URL | Filter and results match the URL |
| NAV-05 | Open a deleted item's URL | Defined not-found view, no stale detail |
| NAV-06 | Open A, then B before A finishes | B remains visible after delayed A response |
| NAV-07 | Navigate back after a filter replacement | No extra entry for the replaced filter |
| NAV-08 | Log out, then revisit a protected route | Access follows current authorization policy |

For NAV-08, verify both visible protected content and service access using authorized synthetic accounts. A hidden button or redirect alone does not establish server-side authorization.

## Diagnostic instrumentation

In an authorized test environment, attach temporary event logging before executing the sequence. The following snippet records event types and restoration state without printing URLs, history state, or credentials.

```javascript
const events = ["popstate", "hashchange", "pageshow", "pagehide"];
const record = (event) => {
  console.log(event.type, performance.now(), event.persisted ?? null);
};
events.forEach((name) => window.addEventListener(name, record));

// Remove instrumentation after the investigation.
const stopNavigationTrace = () => {
  events.forEach((name) => window.removeEventListener(name, record));
};
```

Call `stopNavigationTrace()` when finished. The listeners belong to the current document; install equivalent instrumentation in subsequent documents if needed. This snippet does not observe every router transition, and it does not force BFCache use.

Correlate the trace with router logs, sanitized network records, request identities, and rendered item IDs. Avoid fixed sleeps: use controllable response ordering or explicit observable completion conditions.

## Investigate and prevent regressions

If an earlier response overwrites a newer route, compare the active route identity with the request identity at response handling. A missing cancellation mechanism, incorrect response ownership, or stale store update is a possible cause. Cancellation alone may not prevent every obsolete response from affecting state; verify the actual guard.

For history defects, record the exact sequence of user actions and whether the router adds or replaces entries. Avoid relying on history length alone because it includes entries outside the immediate application scenario.

Use independent assertions for route, selected entity, loading state, and permitted data. Include direct entry, reload, back/forward traversal, and delayed responses in regression coverage.

## Checklist

- [ ] Direct URLs work without hidden prior navigation prerequisites.
- [ ] URL parameters and rendered state agree.
- [ ] Back and forward behavior matches the route contract.
- [ ] Reload and document restoration reconcile current state.
- [ ] Invalid routes have a defined fallback.
- [ ] Obsolete responses cannot overwrite the active route.
- [ ] Protected routes respect current authorization.
- [ ] Focus and scroll restoration meet the product contract.

## References

- [WHATWG HTML Standard, navigation and session history APIs](https://html.spec.whatwg.org/multipage/nav-history-apis.html) — History API and navigation events.
- [MDN pageshow event](https://developer.mozilla.org/en-US/docs/Web/API/Window/pageshow_event) — practical event reference.

See [state transition testing](../02-test-design-techniques/state-transition-testing.md) for modeling navigation sequences.
