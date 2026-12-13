# Chapter III — Web application testing

Web quality depends on the browser, application state, network, and authoritative service. This collection covers observable browser behavior, form submission, compatibility, navigation, identity, session lifecycle, networking, caching, accessibility, and regression planning.

## Published guides

| Guide | Focus |
| --- | --- |
| [Responsive layout testing](responsive-layout-testing.md) | Viewport boundaries, overflow, zoom, and input modes |
| [Form validation and submission](form-validation-and-submission.md) | Native constraints, service validation, and duplicate submissions |
| [Browser compatibility testing](browser-compatibility-testing.md) | Environment matrices, real devices, and diagnostic isolation |
| [Navigation and history](navigation-and-history.md) | Direct routes, history traversal, restoration, and response ordering |
| [Authentication and authorization](authentication-and-authorization.md) | Identity, role, ownership, and tenant access decisions |
| [Session lifecycle testing](session-lifecycle-testing.md) | Expiry, logout, renewal races, and multi-tab state |
| [Network behavior testing](network-behavior-testing.md) | Failure layers, ambiguous writes, retries, and recovery |
| [HTTP caching and offline behavior](http-caching-and-offline-behavior.md) | Freshness, validation, worker lifecycle, and isolation |
| [Accessibility testing](accessibility-testing.md) | Keyboard, focus, assistive technology, and WCAG 2.2 |
| [Web regression checklist](web-regression-checklist.md) | Risk-based release coverage and evidence |

## Approach

Establish the supported environment matrix, identify the product contract, and derive assertions from independent evidence. Record browser and OS versions, build identity, viewport dimensions, and relevant feature flags. Do not confuse a successful HTTP response with a successful user operation.

Use [Chapter II](../02-test-design-techniques/README.md) to derive representative values, boundaries, and state sequences.

## Review status

All initially planned Chapter III topics have published guidance. Technical and maintainer review remain pending.

Return to the [handbook index](../README.md).
