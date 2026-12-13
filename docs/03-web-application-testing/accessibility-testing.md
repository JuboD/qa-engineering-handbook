# Web accessibility testing

**Audience:** QA engineers evaluating web interfaces. **Prerequisites:** a supported browser matrix, synthetic accounts, and an agreed accessibility target.

Use WCAG 2.2 Level AA as the illustrative target in this guide. Confirm the actual contractual and regulatory requirements separately. Level AA includes applicable Level A criteria. A component scan or a sampled journey cannot establish conformance for an entire site.

## Establish the test environment

Record the build, operating system, browser, assistive technology and version, input method, viewport, zoom, and relevant preferences. Example combinations include NVDA with Firefox on Windows, VoiceOver with Safari on macOS, and TalkBack with Chrome on Android. These are starting points, not a universal support matrix.

Use three complementary approaches:

- Automated scanning for detectable markup and contrast problems.
- Manual keyboard, magnification, and visual inspection.
- Assistive technology testing of complete tasks, including error and recovery paths.

Inspect the accessibility tree as diagnostic evidence, but also verify what users can actually perceive and operate. A correct DOM attribute alone is not proof of a usable interaction.

## Fictional scenario: editing a delivery address

A synthetic account can open an address editor in a modal dialog, change fields, submit, correct validation errors, and return to the account page. The product contract requires an accessible confirmation and preservation of entered data after a recoverable validation failure.

| ID | Action | Expected evidence | WCAG 2.2 criterion |
| --- | --- | --- | --- |
| A11Y-01 | Navigate to the editor without a mouse | All required controls can be operated | 2.1.1 |
| A11Y-02 | Open the dialog and traverse controls in both directions | Logical focus sequence and visible indicator | 2.4.3, 2.4.7 |
| A11Y-03 | Navigate near a sticky footer | Focused control is not completely hidden by authored content | 2.4.11 |
| A11Y-04 | Inspect fields with a screen reader | Meaningful names, roles, and states | 4.1.2 |
| A11Y-05 | Submit an invalid postal code | Error identifies the affected field in text | 3.3.1 |
| A11Y-06 | Correct the error and save | A status message, if presented without focus change, is available to assistive technology | 4.1.3 |
| A11Y-07 | Enlarge text to 200% | Text and functionality remain available, subject to criterion exceptions | 1.4.4 |
| A11Y-08 | Test a 320 CSS pixel wide viewport | No unnecessary two-dimensional scrolling or lost content, subject to exceptions | 1.4.10 |
| A11Y-09 | Measure text contrast | Applicable normal text reaches 4.5:1; large text reaches 3:1 | 1.4.3 |
| A11Y-10 | Inspect small icon controls | Target size or an applicable exception satisfies the criterion | 2.5.8 |
| A11Y-11 | Close the dialog using the keyboard | User can leave the modal and continue the task | 2.1.2 |
| A11Y-12 | Repeat the task with a screen reader after a failed save | Error, recovery controls, and final outcome remain understandable | 3.3.1, 4.1.2 |

The criterion references identify relevant checks, not exhaustive evaluations. Consult the normative text for exceptions and exact applicability. For example, target size minimum is 24 by 24 CSS pixels, with exceptions including qualifying spacing; a smaller target is not automatically a failure.

## Modal interaction contract

For this fictional editor, adopt the W3C ARIA Authoring Practices Guide modal pattern as a design reference. On opening, focus enters the dialog at an appropriate element. Tab navigation stays within the active modal, Escape closes it, and closing returns focus to the invoking control or a logical successor if that control is gone.

Verify background content cannot be operated while the modal is active. Check that the dialog has an accessible name and that its modal semantics match actual behavior. A contained tab sequence is intentional when the user has an accessible exit; a dialog that cannot be dismissed by keyboard is a different problem.

Test asynchronous validation while focus is on another field. Verify that a late response does not unexpectedly move focus or erase edits. Record the actual announcement and task outcome rather than requiring identical speech wording across screen readers.

## Contrast and visual boundaries

For a simple opaque foreground and background, use a contrast analyzer with the rendered colors. The following synthetic examples use black or white backgrounds and neutral foreground colors.

| Foreground | Background | Approximate ratio | Normal text AA |
| --- | --- | --- | --- |
| #767676 | #FFFFFF | 4.54:1 | Pass |
| #777777 | #FFFFFF | 4.48:1 | Fail |
| #FFFFFF | #000000 | 21:1 | Pass |

Evaluate against the threshold before rounding. Gradients, transparency, images, and interaction states require inspection of the actual rendered context. Text contrast does not substitute for evaluation of relevant non-text contrast requirements.

## Investigation and reporting

If a save confirmation is visible but not announced, capture the action sequence, focus location, rendered status text, accessibility tree, and assistive technology behavior. A missing live-region semantic, an update before the region exists, or an assistive technology interoperability issue are hypotheses until isolated.

Compare a minimal reproduction with the full application. Preserve the failing browser and assistive technology combination, criterion reference, user impact, and expected outcome. Avoid recording private screen reader speech or account data.

## Regression checklist

- [ ] Critical journeys work without a pointer.
- [ ] Focus remains visible and follows a meaningful sequence.
- [ ] Controls expose useful names, roles, and states.
- [ ] Validation and asynchronous outcomes are perceivable.
- [ ] Zoom, reflow, contrast, and target sizes are evaluated with applicable exceptions.
- [ ] Supported assistive technology combinations are tested.
- [ ] Automated findings are triaged and manual coverage gaps are recorded.
- [ ] A sampled pass is not represented as a conformance certification.

## References

- [W3C WCAG 2.2 Recommendation](https://www.w3.org/TR/WCAG22/) — normative criteria and conformance requirements.
- [W3C ARIA Authoring Practices Guide: modal dialog](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/) — informative interaction pattern.

The address editor, test scenarios, and reporting guidance are original handbook examples.
