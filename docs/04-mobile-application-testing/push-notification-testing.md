# Push notification testing

**Audience:** Mobile QA engineers with authorized test builds and synthetic accounts.

Provider acceptance, device receipt, visible presentation, and user interaction are separate outcomes. APNs is best effort and may reorder messages. FCM acceptance does not establish delivery. Record evidence at each boundary instead of reporting every missing alert as a provider failure.

## Evidence model

| Stage | Evidence |
| --- | --- |
| Business event | Synthetic event ID and intended recipient |
| Registration | Current installation and account association |
| Provider submission | Response and correlation identifier |
| Device receipt | Supported device or SDK diagnostics |
| Presentation | Alert settings, visible UI, and observation time |
| Interaction | Tap, route, authorization, and resulting state |

APNs tokens can change. Verify registration updates reach the service and obsolete account associations are retired. Registration and permission to present alerts are distinct. Never publish raw tokens, credentials, or private payloads.

## Fictional scenario: reading reminders

A reading application sends a reminder containing a synthetic event ID and book ID. The service is authoritative for reminder state. The client must not duplicate logical reminders or expose another account's private content.

| ID | Condition | Expected evidence |
| --- | --- | --- |
| PN-01 | Fresh installation with alerts allowed | Current registration and correct recipient |
| PN-02 | Alerts denied | No disallowed visible alert; app remains usable |
| PN-03 | Foreground receipt | Contract-defined presentation and one logical reminder |
| PN-04 | Background receipt and tap | Correct authorized destination |
| PN-05 | Cold launch from alert | Route resolves after initialization |
| PN-06 | Token changes | Current association replaces obsolete association |
| PN-07 | Account A logs out and B logs in | No new private A content exposed to B |
| PN-08 | Offline beyond configured expiry | Reconcile from service without requiring expired push delivery |
| PN-09 | Repeated event ID | No duplicate logical reminder |
| PN-10 | Older event arrives after newer event | Authoritative state does not regress |
| PN-11 | Two devices for one account | Delivery policy evaluated per installation |
| PN-12 | Alert references deleted book | Safe fallback without restricted content |

Previously queued messages may arrive after logout. Minimize sensitive payload content and revalidate authorization on interaction; do not assume logout retracts provider-accepted messages.

## Delivery and investigation

Test configured expiry and collapse behavior using controlled fixtures. FCM can replace queued messages sharing a collapse key and registration token. APNs has different storage and ordering behavior. Events that must remain discoverable require durable service-side history rather than guaranteed push delivery.

Record OS, build, lifecycle, permission, network, and UTC observation window. Compare registration, provider response, device evidence, and presentation policy. A stale token, OS suppression, or routing failure is a hypothesis until supported by evidence. Background execution and visible alerts are separate outcomes.

## Regression checklist

- [ ] Registration changes and account isolation are covered.
- [ ] Foreground, background, and cold-launch interactions are tested.
- [ ] Offline, expiry, duplicate, and reordered events are considered.
- [ ] Provider acceptance is distinguished from presentation.
- [ ] Tap routing revalidates authorization.
- [ ] Evidence contains no raw tokens or private payloads.

## Related guides

- [Permissions and system interactions](permissions-and-system-interactions.md)
- [Deep links and App Links](deep-links-and-app-links.md)
- [Lifecycle and state restoration](lifecycle-and-state-restoration.md)

## References

- [Apple: Registering your app with APNs](https://developer.apple.com/documentation/usernotifications/registering-your-app-with-apns)
- [Apple: Sending notification requests to APNs](https://developer.apple.com/documentation/usernotifications/sending-notification-requests-to-apns)
- [Firebase: Message lifespan](https://firebase.google.com/docs/cloud-messaging/customize-messages/setting-message-lifespan)
