# Chapter III — Web application testing

Web quality depends on the browser, application state, network, and authoritative service. This collection starts with observable browser behavior and form submission.

## Published guides

| Guide | Focus |
| --- | --- |
| [Responsive layout testing](responsive-layout-testing.md) | Viewport boundaries, overflow, zoom, and input modes |
| [Form validation and submission](form-validation-and-submission.md) | Native constraints, service validation, and duplicate submissions |

## Approach

Establish the supported environment matrix, identify the product contract, and derive assertions from independent evidence. Record browser and OS versions, build identity, viewport dimensions, and relevant feature flags. Do not confuse a successful HTTP response with a successful user operation.

Use [Chapter II](../02-test-design-techniques/README.md) to derive representative values, boundaries, and state sequences.

## Planned coverage

Browser compatibility, navigation and routing, authentication and authorization, session lifecycle, network and caching behavior, accessibility, and web regression checklists remain planned.

Return to the [handbook index](../README.md).
