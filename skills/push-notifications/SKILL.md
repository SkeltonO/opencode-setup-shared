---
name: push-notifications
description: "Use when implementing push notifications in mobile apps — permission prompts and timing, device token registration and refresh, APNs (token auth, environments) and FCM HTTP v1, Expo push service, notification vs data payloads, Android channels, iOS categories, opening deep links, server-side fan-out, invalid token cleanup, and debugging delivery."
license: MIT
---

# Push Notifications

## When to Use This Skill
- Adding push to a native, React Native, Flutter, or Expo app
- Notifications not delivered on one platform
- Designing notification content and opt-in

## Architecture
```
App → requests permission → gets device token → sends to your backend (user_id, token, platform)
Backend → APNs (iOS) / FCM (Android, and optionally iOS) → device
```
Store tokens per device; one user has many devices.

## Permissions
- Ask in context (after the user does something notifications help with), not on first launch.
- Show a soft pre-prompt explaining value before the system dialog — iOS only asks once.
- Android 13+ requires the `POST_NOTIFICATIONS` runtime permission.
- iOS provisional authorisation delivers quietly without a prompt.

## Payloads
FCM HTTP v1:
```json
{
  "message": {
    "token": "<device-token>",
    "notification": { "title": "Order shipped", "body": "Your order #1042 is on the way" },
    "data": { "url": "myapp://orders/1042" },
    "android": { "notification": { "channel_id": "orders" }, "priority": "high" },
    "apns": { "payload": { "aps": { "sound": "default", "thread-id": "orders" } } }
  }
}
```
- **Notification** messages are shown by the OS; **data-only** messages wake the app to handle (and can be throttled/delayed, especially on iOS).
- Create Android notification channels per category so users can control them.
- Keep payloads small (4 KB limit).

## Expo
```ts
const { status } = await Notifications.requestPermissionsAsync();
const token = (await Notifications.getExpoPushTokenAsync({ projectId })).data;
// backend POSTs to https://exp.host/--/api/v2/push/send, then checks receipts
```

## Opening deep links
Read the `data.url` from the notification response listener and route to
that screen; handle both cold start (app launched by tap) and warm state.

## Token lifecycle
- Tokens change: re-register on every app start and on refresh callbacks.
- Remove tokens on logout and when APNs/FCM report them invalid (`Unregistered`, `BadDeviceToken`, HTTP 410).

## Debugging
- iOS: use the matching APNs environment (sandbox for debug builds, production for TestFlight/App Store); check the Push Notifications capability and key/team ids.
- Android: check the `google-services.json` project, battery optimisation, and channel importance.
- Log provider response codes for every send.

## Rules
- Respect quiet hours and frequency caps; every irrelevant push risks an opt-out.
- Never put sensitive data in notification text (lock screens).
