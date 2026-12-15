# Deep links, Universal Links, and Android App Links

**Audience:** Mobile QA engineers testing external navigation. **Prerequisites:** [Lifecycle and state restoration](lifecycle-and-state-restoration.md).

Separate link resolution by the operating system from routing inside the app and authorization by the service. A verified domain association does not authorize the user to read protected content.

## Platform boundaries

iOS Universal Links associate web URLs with an app through its associated-domains entitlement and the website association file. Apple-managed caching can delay association changes; inspect the deployed configuration and device behavior before attributing a failure to routing. Safari may keep same-domain navigation in the browser intentionally.

Android App Links use verified web-domain associations. Record the installed package, signing identity, host, verification state, OS version, and user link preferences. Custom schemes are a separate mechanism and must not be treated as equivalent to verified HTTPS associations.

## Fictional routing contract

A test catalog uses the reserved example domain and synthetic item IDs. A valid link to item 42 opens its detail when authorized. A signed-out user authenticates before accessing protected content. The app must not execute a destructive action merely because a URL was opened.

| ID | Condition | Expected behavior |
| --- | --- | --- |
| DL-01 | Valid link, cold launch | Correct item after initialization |
| DL-02 | Valid link, warm app | Correct item without duplicate destination |
| DL-03 | App not installed | Supported browser fallback |
| DL-04 | Signed out, protected item | Authenticate, then recheck access |
| DL-05 | Signed in, unauthorized item | Safe denial; no protected content |
| DL-06 | Deleted item | Defined unavailable state |
| DL-07 | Malformed item identifier | Reject safely |
| DL-08 | Repeated identical link | One logical destination under this contract |
| DL-09 | Different link during pending fetch | Latest destination remains authoritative |
| DL-10 | Association missing or unverified | OS-dependent fallback; no false routing claim |
| DL-11 | User prefers browser | Respect platform preference |
| DL-12 | Back navigation after link | Contract-defined stack and exit behavior |

## Diagnostic layers

| Layer | Evidence |
| --- | --- |
| Link source | Exact sanitized URL, originating app, tap context |
| OS resolution | Installed build, association status, user preferences |
| App routing | Parsed route, lifecycle entry, correlation ID |
| Service access | Synthetic account, resource ID, authorization outcome |
| Presentation | Destination, navigation stack, loading and error state |

Use real taps from representative source apps as well as controlled invocation. Directly invoking an app handler may bypass OS resolution and cannot alone prove association correctness.

For Android, the following read-only diagnostic command can inspect link verification on supported devices (Android 12 or later). Replace the fictional package with the authorized test package.

```sh
adb shell pm get-app-links com.example.catalog
```

For iOS, inspect the signed entitlement and deployed association file, then follow Apple's Universal Links debugging guidance. Record whether the link originated in Safari on the same domain, another domain, or another app.

## Investigation and regression

If a repeated link produces duplicate screens, compare delivery count, routing events, destination identity, and response ordering. Duplicate callbacks and repeated navigation insertion are competing hypotheses. If the app never receives the link, investigate OS resolution before debugging the internal router.

Validate URL parameters and enforce authorization independently. Avoid logging tokens or sensitive query values. Test malformed inputs using harmless synthetic URLs in an authorized environment.

## Checklist

- [ ] Cold and warm entry paths are covered.
- [ ] Installed and absent-app behavior is distinguished.
- [ ] Association verification and internal routing are tested separately.
- [ ] Protected routes enforce authorization after authentication.
- [ ] Repeated links and delayed responses preserve the intended destination.
- [ ] Browser preferences and navigation context are recorded.
- [ ] Diagnostic evidence contains no credentials or private URLs.

## References

- [Apple associated domains](https://developer.apple.com/documentation/xcode/supporting-associated-domains).
- [Apple Universal Links debugging](https://developer.apple.com/documentation/technotes/tn3155-debugging-universal-links).
- [Apple Universal Links handling](https://developer.apple.com/documentation/xcode/supporting-universal-links-in-your-app).
- [Android App Links verification](https://developer.android.com/training/app-links/verify-android-applinks).
