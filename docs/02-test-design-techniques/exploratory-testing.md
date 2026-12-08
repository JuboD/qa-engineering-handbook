# Exploratory testing

**Audience:** QA engineers investigating unfamiliar, changing, or poorly understood behavior.

Exploratory testing is a feedback-driven activity in which learning about the product informs test design, execution, and evaluation during the session. It complements systematic techniques; it does not mean testing randomly or abandoning evidence and coverage.

## Session structure

A charter defines the mission, scope, risk, and boundaries rather than prescribing every action. Time-boxed sessions and debriefs are useful management practices, not mandatory features of every exploratory activity.

| Element | What to record |
| --- | --- |
| Mission | Risk or behavior to explore |
| Scope | Feature, build, device, environment, and account |
| Resources | Test data, diagnostics, controllable dependencies |
| Time box | Planned focus duration and interruptions |
| Notes | Actions, observations, questions, and evidence |
| Debrief | Findings, coverage gaps, follow-up and owners |

## Fictional session: stale state after tab switching

**Mission:** Explore whether a mobile content feed reconciles overlapping refresh and navigation operations without displaying stale, duplicated, or unauthorized content.

**Scope:** An authorized test build, two tabs, a synthetic account, and controllable service response delays. No production data or external traffic manipulation.

**Time box:** 45 minutes (example). Spend the first portion establishing normal behavior, then explore sequencing and interruptions, and finish by consolidating evidence.

| Exploration direction | Questions and evidence |
| --- | --- |
| Baseline | What content identifiers and loading states appear in each tab? |
| Delayed refresh | What happens if tab A refresh completes after switching to tab B? |
| Rapid navigation | Do repeated switches create duplicate subscriptions or inconsistent UI? |
| Network recovery | Are pending states and retries reconciled after connectivity returns? |
| Session change | Is previously authorized content cleared or revalidated as required? |

A delayed response can be controlled using a test double or authorized network tooling. Use correlation IDs and timestamps where available rather than relying on a screen recording alone. Preserve original evidence securely and sanitize any artifact before sharing.

## From observation to investigation

If a stale item appears, capture its ID, preceding action sequence, request order, device state, and expected tab contents. Establish whether the observation is reproducible. Compare a normal sequence with an intentionally delayed sequence while changing one meaningful factor at a time.

Incorrect response ownership, cache-key collisions, duplicate event subscriptions, and server-side data inconsistencies are competing hypotheses. Do not promote one to a confirmed cause without supporting evidence.

A time-boxed session may produce questions rather than defects. For example, the expected behavior when a tab refresh fails may be undefined. Record the specification gap instead of inventing an expected result.

## Debrief example

The following is an illustrative reporting structure, not actual test results.

- Covered: tab switches during refresh, delayed responses, and network restoration on one device.
- Not covered: process termination, other OS versions, and account switching across devices.
- Findings: document any observed failure with reproducible evidence; distinguish blocked and inconclusive conditions.
- Follow-up: agree on unclear behavior, isolate the failure, and convert confirmed risk into deterministic regression coverage.

## Reusable session record

| Field | Value |
| --- | --- |
| Charter ID | |
| Mission and risk | |
| Build and environment | |
| Data and tools | |
| Planned and actual duration | |
| Coverage and gaps | |
| Evidence and questions | |
| Findings and follow-up | |

## Checklist

- [ ] The mission and risk are explicit.
- [ ] Testing adapts to new evidence without silently expanding beyond scope.
- [ ] Notes preserve relevant actions, data, conditions, and observations.
- [ ] Unclear requirements are distinguished from defects.
- [ ] A debrief records covered and uncovered areas.
- [ ] Reproducible findings inform regression tests and follow-up.

## Related topics

- [State transition testing](state-transition-testing.md)
- [Error guessing](error-guessing.md)

## References

- [ASTQB, CTFL section 4.4, experience-based techniques](https://astqb.org/4-4-experience-based-test-techniques/) — exploratory testing and error guessing.
