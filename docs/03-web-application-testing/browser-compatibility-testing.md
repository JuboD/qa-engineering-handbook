# Browser compatibility testing

**Audience:** Web QA engineers. **Prerequisites:** a supported-browser policy, test build, and controlled test accounts.

Compatibility is the ability to deliver the required behavior across supported environments. Identical pixels are not necessarily required; equivalent functionality, readable content, and accessible interaction are more useful acceptance criteria unless the design contract specifies exact rendering.

## Define the environment matrix

Browser branding, rendering engine, operating system, and device are separate dimensions. Chromium-based browsers commonly share Blink, Firefox uses Gecko, and Safari uses WebKit. Shared engines do not guarantee identical behavior because browser versions, settings, integration, and policies differ. Record the actual platform and engine rather than inferring it from a user-agent string.

| Dimension | Evidence to record |
| --- | --- |
| Browser | Product, full version, release channel |
| Platform | OS version, device, architecture where relevant |
| Display | CSS viewport, device pixel ratio, zoom |
| Input | Mouse, keyboard, touch, assistive technology |
| Profile | Clean or existing profile, relevant settings and extensions |
| Application | Build, feature flags, locale, test account role |

Select environments using the supported-browser agreement, privacy-preserving usage data if available, and business impact. Include representative older supported versions and high-risk platform-specific integrations. Do not invent traffic percentages to justify coverage.

## Fictional example: document portal

Assume a portal supports current approved desktop browser versions and selected mobile devices. The following matrix is a planning example, not an executed test report.

| ID | Environment | Priority coverage |
| --- | --- | --- |
| BC-01 | Chrome on Windows | Upload, keyboard navigation, download |
| BC-02 | Edge on Windows | Download and enterprise-policy differences |
| BC-03 | Firefox on Windows | Form controls, layout, focus, upload |
| BC-04 | Safari on macOS | File selection, navigation, session restoration |
| BC-05 | Safari on iOS | Touch, viewport changes, file picker |
| BC-06 | Chrome on Android | Touch, keyboard, file selection |

Run critical journeys on every required environment. Apply [pairwise testing](../02-test-design-techniques/pairwise-testing.md) to lower-risk configuration combinations only after preserving mandatory platform coverage.

## Automation and physical devices

WebDriver defines a browser-control protocol. Automated browser tests can verify navigation, element state, and interaction, but the harness and driver versions must be recorded. A successful automated click is not sufficient evidence that every real input mode works.

Viewport emulation is useful for layout investigation. It does not reproduce all OS integrations, mobile keyboards, hardware capabilities, or browser policies. Validate high-risk native interactions on actual supported devices.

Prefer feature detection and a documented fallback over assumptions based solely on browser names. Test both the supported feature path and the fallback where the product promises one.

## Diagnostic workflow

1. Reproduce the same scenario with the same account, build, and fixture in a reference browser and the affected browser.
2. Compare console errors, request outcomes, computed styles, element geometry, and feature availability.
3. Repeat in a clean profile, preserving the original reproduction conditions separately.
4. Reduce the behavior to a minimal example when practical. Compare against the applicable web standard and implementation evidence.
5. Record the observed difference and its impact. An engine defect, unsupported API, extension conflict, or application assumption remains a hypothesis until supported.

For example, a missing upload button in one browser could result from CSS clipping, a failed script, or a feature flag. A screenshot alone does not distinguish these causes.

## Release checklist

- [ ] Supported environments and exclusions are documented.
- [ ] Critical journeys run on every mandatory environment.
- [ ] Browser, OS, build, and profile details accompany results.
- [ ] Keyboard and touch behavior are tested where applicable.
- [ ] Real-device coverage addresses native integrations.
- [ ] Known differences are assessed against acceptance criteria.
- [ ] Regression tests preserve the affected environment and reproduction.

## References

- [W3C WebDriver, working draft](https://www.w3.org/TR/webdriver2/) — browser automation interface; draft status must not be confused with a final recommendation.
- [WHATWG HTML Standard](https://html.spec.whatwg.org/) — normative HTML behavior.

See also [responsive layout testing](responsive-layout-testing.md) and [navigation and history](navigation-and-history.md).
