# Device compatibility testing

**Audience:** Mobile QA engineers selecting representative iOS and Android configurations for release testing.

Device compatibility is the ability to complete supported workflows correctly across the intended device, OS, display, input, and resource conditions. A list of device model names alone does not describe the coverage. Two phones with similar screens may have different OS behavior, memory pressure, or camera capabilities; one device can expose multiple window sizes.

## Define the supported environment

Before execution, obtain the release contract: minimum supported OS, target distribution channels, required device capabilities, supported orientations, form factors, and product-specific accessibility requirements. Separate declared support from devices merely available in the test lab. Treat unsupported combinations as explicit exclusions, not failed tests.

| Dimension | Representative conditions | Typical failure |
| --- | --- | --- |
| OS | Oldest supported, widely used, and newest supported release | API or permission behavior differs |
| Window | Small and large content area, resize, multi-window where supported | Controls clipped or covered |
| Display | Density, cutouts, safe areas, system insets, large text | Unreachable primary action |
| Hardware | Supported camera, sensor, audio, and absent optional capability | Crash or no fallback |
| Resources | Lower-memory supported device, limited storage, thermal pressure | Lost draft or interrupted operation |
| Input | Touch, keyboard, assistive technology where applicable | Navigation or submission inaccessible |
| Locale | Long translated labels, right-to-left content, local formats | Overlap or incorrect data interpretation |

Use authorized, aggregate product analytics to refine representative configurations when available. Otherwise record explicit assumptions instead of inventing usage percentages.

## Select devices by risk

1. Identify changed features and workflows where environment variation can affect the result.
2. Select at least one configuration for each materially different supported capability or platform boundary.
3. Group equivalent conditions and use pairwise coverage for lower-risk interactions. Explicitly add combinations with known failures or three-way dependencies.
4. Run critical journeys on real devices, including an older supported device and a relevant current device for each platform where feasible.
5. Record untested environments, their risk, and the owner accepting any release exposure.

A simulator or emulator helps expand layout, configuration, and supported OS coverage. Apple explicitly distinguishes simulated environments from actual device hardware and performance. A simulated camera or successful layout test is not evidence of physical camera, Bluetooth, thermal, or battery behavior. Select physical hardware for assertions that depend on those characteristics.

## Adaptive layouts and state

Android adaptive design uses the available app window, not just the nominal device screen size. A fold, rotation, or multi-window resize can alter that available space. A fold or hinge can also obstruct content or affect where it is appropriate to place controls. Use the app's actual layout breakpoints and supported form factors to derive test values.

On iOS, evaluate the usable content area, system overlays, larger text, and any supported iPad windowing modes. Do not infer a layout rule from the marketed screen diagonal.

For every supported layout transition, assert more than visual appearance:

- Primary actions and meaningful content remain reachable.
- Selected item, navigation context, and unsaved input survive according to the feature contract.
- Active media capture or playback behaves as designed; interruption is signaled when continuity is impossible.
- Reinitialization does not create duplicate requests, duplicate media, or repeated permission prompts.
- Focus and accessibility labels remain meaningful.

## Fictional worked example: field inspection app

A fictional application supports phones and tablets, with a single-pane editor below its own layout threshold of 720 logical units and a two-pane editor at or above the threshold. These values describe this invented product, not platform-defined standards. Test the layout using a fixture with an unsaved note, one attachment, and a selected inspection record.

| Case | Condition | Expected evidence |
| --- | --- | --- |
| DC-01 | Window width 719 | Single pane; editor actions reachable |
| DC-02 | Window width 720 | Two panes; selected record preserved |
| DC-03 | Window width 721 | Two panes; no duplicated content |
| DC-04 | Resize 719 → 721 → 719 | Same record, note, and attachment; no unintended save |
| DC-05 | Large text on smallest supported window | Meaningful labels and controls accessible |
| DC-06 | Foldable changes posture, if supported | Controls avoid obstructed area; selection preserved |
| DC-07 | Optional camera unavailable or denied | Existing attachment retained; clear alternative or recovery |
| DC-08 | Lower-memory real device, background and return | State restored per contract; no duplicate upload |
| DC-09 | Right-to-left locale and long labels | Correct semantic ordering and readable controls |
| DC-10 | Oldest supported OS, actual release build | Critical journey works without calls to unsupported capabilities |

Test width boundaries in an adjustable environment, then confirm high-risk scenarios on representative physical devices. A pass in this matrix does not establish universal compatibility.

## Evidence and triage

Record device model, physical or virtual execution, exact OS build, app version and build number, form factor, orientation, available window dimensions, display and text settings, locale, and account or fixture state. For hardware-specific failures, record the relevant capability and peripheral version when available.

If submission disappears after rotation, first compare the same build and input while changing only the window size or orientation. Layout constraints, lifecycle recreation, keyboard insets, and state restoration are candidate causes. Verify them with layout hierarchy, authorized logs, and a minimal reproducible scenario before escalating a device-specific root cause.

## Release checklist

- [ ] Support boundaries and exclusions are documented.
- [ ] Each high-risk OS, window, and hardware boundary has representative coverage.
- [ ] Physical-device results are distinguished from virtual-device results.
- [ ] Layout transitions include state, accessibility, and side-effect assertions.
- [ ] Reproducible compatibility defects include exact environment evidence.
- [ ] Untested combinations and residual release risks are communicated.

## Related guides

- [Mobile platform architecture](mobile-platform-architecture.md)
- [Lifecycle and state restoration](lifecycle-and-state-restoration.md)
- [Pairwise testing](../02-test-design-techniques/pairwise-testing.md)
- [Boundary value analysis](../02-test-design-techniques/boundary-value-analysis.md)
- [Mobile regression checklist](mobile-regression-checklist.md)

## References

- [Android: Get started with adaptive apps](https://developer.android.com/develop/adaptive-apps/guides/get-started-with-adaptive-apps)
- [Android: Make your app fold aware](https://developer.android.com/develop/adaptive-apps/guides/foldables/make-your-app-fold-aware)
- [Apple: Running your app on simulated or physical devices](https://developer.apple.com/documentation/xcode/running-your-app-on-simulated-or-physical-devices)
