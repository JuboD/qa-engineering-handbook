# Responsive layout testing

**Audience:** QA engineers testing browser interfaces. **Prerequisites:** access to an authorized test environment and the supported viewport and browser requirements.

Responsive behavior depends on available layout space, content, and input capabilities, not merely the device's marketing name. CSS media queries can select styles according to viewport dimensions and other environment characteristics. A physical screen resolution is not interchangeable with a viewport width in CSS pixels.

## Establish the test model

Record the browser version, OS, viewport width and height in CSS pixels, zoom, device pixel ratio, orientation, locale, and input method. Distinguish actual devices from desktop browser emulation. Emulation is useful for reproducible layout checks but cannot establish real-device keyboard, touch, or browser chrome behavior.

Inspect the applicable styles and identify actual layout thresholds. Use the product's supported dimensions rather than assuming standard device sizes are sufficient.

## Fictional scenario: catalog layout

A catalog uses one column below 600 CSS pixels, two columns from 600 up to but excluding 1024, and three columns at 1024 and above. Assume no other layout rules override these thresholds.

| Test | Viewport width | Expected columns |
| --- | --- | --- |
| RL-01 | 599 | 1 |
| RL-02 | 600 | 2 |
| RL-03 | 601 | 2 |
| RL-04 | 1023 | 2 |
| RL-05 | 1024 | 3 |
| RL-06 | 1025 | 3 |

These integer probes target the specified thresholds; fractional CSS pixel widths may also occur and deserve coverage if the implementation uses potentially overlapping or gapped conditions.

For each width, verify card order, readable labels, usable controls, and absence of unintended clipping. A correct column count alone is not a sufficient oracle. Repeat with long translated labels, missing images, and a partially populated final row.

## Diagnostic procedure

1. Reproduce with a fixed viewport and synthetic data.
2. Inspect the active media query and computed styles for the affected element.
3. Compare its bounding rectangle with its containing block and intended scroll region.
4. Change one factor at a time: content length, width, zoom, font availability, or orientation.
5. Compare the result on another supported browser and a physical device where relevant.

A fixed minimum width, intrinsic content sizing, or a conflicting style rule may explain overflow. These are hypotheses until computed styles and a controlled reproduction support the conclusion.

Horizontal scrolling may be intentional in a table or carousel. Do not classify all horizontal overflow as a defect without identifying the intended scroll container and applicable accessibility requirements.

## Regression checklist

- [ ] Exercise both sides and the exact value of each relevant threshold.
- [ ] Check portrait and landscape where supported.
- [ ] Test zoom, enlarged text, and long localized strings.
- [ ] Check keyboard focus visibility and touch interaction on appropriate devices.
- [ ] Verify sticky controls and dialogs do not obscure essential content.
- [ ] Check resizing while a dialog, menu, or form is open.
- [ ] Record browser versions and distinguish emulation from physical-device results.

## References

- [W3C Media Queries Level 3](https://www.w3.org/TR/mediaqueries-3/) — viewport-dependent media features.
- [Boundary value analysis](../02-test-design-techniques/boundary-value-analysis.md) — deriving threshold probes.
