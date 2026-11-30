---
title: "SDK Development Guide > Push Notifications"
id: 360037753291
url: https://support.countly.com/hc/en-us/articles/360037753291-SDK-Development-Guide
section: "Advanced"
edited_at: 2026-11-30T13:40:31Z
page: ../sdk-development-guide.md
---

## Push Notifications

### Exposed Methods

**Config Methods**

```text
CountlyConfig.push.setMessagingProvider(provider: MessagingProvider)
CountlyConfig.push.setTestMode(mode: PushTestMode)
CountlyConfig.push.setSendPushTokenAlways(enabled: boolean)
CountlyConfig.push.disableAutomaticDisplay()
CountlyConfig.push.setNotificationActionHandler(handler: PushActionHandler)
CountlyConfig.push.setAllowedLinkSchemes(schemes: String[])
CountlyConfig.push.setAllowedIntentTargets(allowList: List<String>)
```

**Instance Methods**

```text
CountlyInstance.askForNotificationPermission()
CountlyInstance.askForNotificationPermission(options, completionHandler)
CountlyInstance.onTokenRefresh(token: String, provider: MessagingProvider)
CountlyInstance.recordPushNotificationToken()
CountlyInstance.clearPushNotificationToken()
CountlyInstance.recordActionForNotification(payload, buttonIndex: Int)
```

A method that has no meaning on a platform is left out there: **setMessagingProvider** exists only where the platform has more than one push service (Android), **setTestMode** only where tokens come from Apple's push service, **setAllowedIntentTargets** only where a tap starts an app component through an intent (Android), and **onTokenRefresh** only where the app, not the SDK, receives the token.

### Implementation Details

For config method **setMessagingProvider**

```text
CountlyConfig.push.setMessagingProvider(provider: MessagingProvider)
```

**Valid values:** provider: FCM (Firebase Cloud Messaging) or HMS (Huawei Push Kit)

**Logic:** Chooses the push service the token comes from, on platforms with more than one.

- When it is not set, the SDK uses the first service it finds in the app: FCM, then HMS
- When the chosen service is not in the app but the other one is, the SDK uses the other one. When neither is, push is not started and an error is logged
- The service decides how the token is sent ("token_provider", see Networking and Params) and the platform value of action events ("a" for FCM, "h" for HMS)
- The SDK stores the service, so that a message that arrives before init can be handled

For config method **setTestMode**

```text
CountlyConfig.push.setTestMode(mode: PushTestMode)
```

**Valid values:** mode: PRODUCTION (0, default), DEVELOPMENT (1) or TEST_DISTRIBUTION (2)

**Logic:** Tells the server which environment of Apple's push service (APNs) the token belongs to. Only SDKs that send APNs tokens (iOS, iPadOS, macOS, visionOS) offer it.

- PRODUCTION (0): App Store builds. The server sends through the production gateway
- DEVELOPMENT (1): builds signed with a development profile, such as debug builds run from Xcode. The server sends through the sandbox gateway
- TEST_DISTRIBUTION (2): TestFlight and ad hoc builds. The server sends through the production gateway, but keeps these tokens apart from App Store ones
- Sent as "test_mode" with every APNs token, including 0. The server ignores an APNs token that comes without it
- The other push services have a single environment. The SDK does not send "test_mode" for them, and the server would ignore it

For config method **setSendPushTokenAlways**

```text
CountlyConfig.push.setSendPushTokenAlways(enabled: boolean)
```

**Logic:** By default the SDK sends the token only while the user allows the app to show notifications (see Token Lifecycle). When enabled, the SDK sends the token without that permission, so that silent pushes (background data, nothing shown) can reach the app.

- Default is false
- A device that cannot show notifications still counts as "sent" in visible campaigns. Enable it only for apps that rely on silent pushes
- Browser SDKs don't offer it: a browser cannot subscribe without permission

For config method **disableAutomaticDisplay**

```text
CountlyConfig.push.disableAutomaticDisplay()
```

**Logic:** Stops the SDK from showing Countly messages that arrive while the app is in the foreground, so that the app can present them in its own way.

- Messages that arrive while the app is in the background are shown as usual
- Taps on system notifications are still recorded by the SDK
- The app records taps on its own presentation with recordActionForNotification; otherwise those clicks are missing from the campaign results
- Not needed where the app itself decides, for every message, whether to call the SDK's display helper (for example from its messaging service)

For config method **setNotificationActionHandler**

```text
CountlyConfig.push.setNotificationActionHandler(handler: PushActionHandler)
```

**Logic:** Lets the app handle the link of a tapped notification itself, for example to route its own deep link to the right screen.

- The handler gets the link of the tapped part, the body ("c.l") or the button ("c.b"), and the message
- If it returns true, the SDK opens nothing. If it returns false, throws, or no handler is set, the SDK opens the link (see Action and URL Handling)
- The action event is recorded before the handler is called, whatever the handler returns
- It is called for every tap the SDK handles: on system notifications and on the SDK's own in-app presentation alike
- Browser SDKs don't offer it: links are opened by the service worker, where page code does not run (see Browser SDKs)

For config method **setAllowedLinkSchemes**

```text
CountlyConfig.push.setAllowedLinkSchemes(schemes: String[])
```

**Logic:** Sets the URI schemes that notification links may open, matched without regard to case, for example ["https", "myapp"].

- When the list is empty (the default), any scheme except the dangerous ones is allowed: "file", "content", "javascript", "jar", "zip", "intent" and "data". Web links and the app's own deep links keep working
- A refused link is not opened and is logged as a warning. The action event is still recorded
- Browser SDKs open only http and https links and don't offer this setting

For config method **setAllowedIntentTargets**

```text
CountlyConfig.push.setAllowedIntentTargets(allowList: List<String>)
```

**Logic:** For platforms where a notification tap starts an app component through an intent (Android). Lists the components, by fully qualified class name, that a notification may start.

- Even without a list, the SDK starts only components of the app's own package
- With a list, the target's class must also be in it, even when it belongs to the app's own package
- A tap whose target is refused opens nothing and is logged as a warning
- Protects against a crafted payload that tries to open another app's screen, or a screen of this app that is not meant to be opened from outside

For instance method **askForNotificationPermission**

```text
CountlyInstance.askForNotificationPermission()
CountlyInstance.askForNotificationPermission(options, completionHandler)
```

**Logic:** Shows the platform's dialog that asks the user to allow notifications. Every SDK for a platform with such a runtime permission offers it.

- The first form asks for alerts, sounds and badges. The second chooses the types, where the platform supports this, and reports the answer (granted, error) to the completion handler
- When permission is granted, the SDK sends the token (see Token Lifecycle)
- The platform shows its dialog only once. When the user has already answered, the call reports that answer without a dialog
- Browser SDKs must call it from a user gesture, such as a click. Browsers refuse permission prompts that are not

For instance method **onTokenRefresh**

```text
CountlyInstance.onTokenRefresh(token: String, provider: MessagingProvider)
```

**Logic:** Hands a new or refreshed token to the SDK, on platforms where the app receives it: from the messaging service's new-token callback, and from the token request the app makes at every start.

- The SDK sends it as described in Token Lifecycle
- The same token and provider within 60 seconds are ignored, so that a token reported from two places at start is sent once

For instance method **recordPushNotificationToken / clearPushNotificationToken**

```text
CountlyInstance.recordPushNotificationToken()
CountlyInstance.clearPushNotificationToken()
```

**Logic**

`recordPushNotificationToken`

- Sends the current token again for the current device ID, after the usual checks (consent, permission)
- Normally not needed: the SDK sends the token itself at every start, after a device ID change, and after the server URL or the app key changes (see Changing the Server URL and Changing the App Key)

`clearPushNotificationToken`

- Sends an empty token for the current device ID, so that the server stops sending pushes to this device for this user (see Networking and Params)
- It is a one-off: the token is sent again at the next start while consent and permission allow it. To stop pushes for good, the app removes the "push" consent (see Consent)
- Browser SDKs: the matching call also unsubscribes the browser and remembers the opt-out (see Browser SDKs)

For instance method **recordActionForNotification**

```text
CountlyInstance.recordActionForNotification(payload, buttonIndex: Int)
```

**Logic:** Records the action event for a Countly message that the app presented itself.

- buttonIndex: 0 for the body, 1 for the first button, 2 for the second
- The message ID is read from the payload ("c.i"). A payload without it is ignored with a warning
- Records the same event that the SDK records for its own notifications (see Actioned Events)

### General Information

Push notifications reach a device through the push service of its platform. The SDK gets the device's token from that service, registers it on the Countly server, shows the Countly messages that arrive (where the platform leaves this to the app) and records the user's taps. SDKs for platforms without a push service, such as desktop and server SDKs, don't offer this feature.

The push services, and how the server tells them apart:

| Push service | Platforms | Platform key | Token parameters |
|---|---|---|---|
| Firebase Cloud Messaging (FCM) | Android | a | `android_token`, `token_provider=FCM` |
| Huawei Push Kit (HMS) | Android, on devices without Google services | h | `android_token`, `token_provider=HMS` |
| Apple Push Notification service (APNs) | iOS, iPadOS, macOS, visionOS | i | `ios_token`, `test_mode` |
| Web Push, with VAPID keys | Browsers | w | `web_token`, `token_provider=WEB` |

The general flow is:

1. Ask the user for permission to show notifications, where the platform requires it.
2. Get a token from the push service.
3. Send the token to the server, when consent and permission allow it (see Token Lifecycle).
4. When a Countly message arrives, show it, unless it is a silent push. Leave other providers' messages alone (see Displaying Notifications).
5. When the user taps the notification or one of its buttons, record a `[CLY]_push_action` event and open the link.

### Push Notification Payload Structure

Every Countly message has a Countly part, under the key `"c"`. Its fields are:

```text
"i"  - message ID, a 24-character hexadecimal string. Always present; used for
       action events
"l"  - link to open when the body is tapped
"b"  - buttons, at most 2, in display order. Each one has:
       "t" - button title
       "l" - button link
"m"  - media URL (image) on FCM, HMS and Web Push
"a"  - media URL on APNs (an image, GIF, audio or video attachment)
"e"  - user properties that the campaign asked to include ("Send User Data")
"li" - large icon on FCM and HMS: an image URL, or the name of an image bundled
       in the app
"ck" - collapse key on FCM and HMS (see Displaying Notifications)
```

The layout differs per push service, because each service has its own message format:

- **FCM and HMS** - a data-only message: one flat map of strings. The Countly fields are top-level keys with a "c." prefix ("c.i", "c.l", "c.m"), and "c.b" holds the buttons array as a JSON string. User properties are "c.e.\<name>" keys. "title", "message", "sound" and "badge" (a number written as a string) are top-level keys too. The system shows nothing by itself; the SDK displays the message.
- **APNs** - the title and text are in `aps.alert` (`title`, `body` and `subtitle`), next to `aps.sound` and `aps.badge`. The Countly part is a nested `c` object. `aps.mutable-content` is 1 when the message has media or buttons, so that the SDK's notification service extension can add them.
- **Web Push** - one JSON object, with `title`, `message`, `icon`, `tag` (the collapse key) and `requireInteraction` at the top, and the Countly part as a nested `c` object.

Custom data that the campaign adds ("Send JSON") arrives as more keys: at the top level on APNs and Web Push, and as flattened string keys on FCM and HMS. The SDK passes it to the app unchanged.

A Countly message without a title and a text is a **silent push**. On APNs it has `aps.content-available` set to 1 and no `aps.alert`. A message without `c.i` is not a Countly message.

FCM and HMS example:

```text
{
  "data": {
    "c.i": "598e7e0f4d8c000001000001",
    "title": "Your title",
    "message": "Your message",
    "sound": "default",
    "badge": "1",
    "c.l": "https://example.com",
    "c.m": "https://example.com/image.jpg",
    "c.b": "[{\"t\":\"Accept\",\"l\":\"https://example.com/accept\"},{\"t\":\"Decline\",\"l\":\"https://example.com/decline\"}]"
  }
}
```

APNs example:

```text
{
  "aps": {
    "alert": { "title": "Your title", "body": "Your message" },
    "sound": "default",
    "badge": 1,
    "mutable-content": 1
  },
  "c": {
    "i": "598e7e0f4d8c000001000001",
    "l": "https://example.com",
    "a": "https://example.com/image.jpg",
    "b": [
      { "t": "Accept", "l": "https://example.com/accept" },
      { "t": "Decline", "l": "https://example.com/decline" }
    ]
  }
}
```

Web Push example:

```text
{
  "title": "Your title",
  "message": "Your message",
  "icon": "https://example.com/icon.png",
  "c": {
    "i": "598e7e0f4d8c000001000001",
    "l": "https://example.com",
    "m": "https://example.com/image.jpg",
    "b": [
      { "t": "Accept", "l": "https://example.com/accept" },
      { "t": "Decline", "l": "https://example.com/decline" }
    ]
  }
}
```

### Displaying Notifications

Who shows a notification depends on the push service. APNs messages are shown by the system; the SDK's notification service extension adds the media and buttons first. FCM and HMS messages are data-only, so the SDK builds and shows the notification, called from the app's messaging service. Web Push messages are shown by the SDK's service worker.

Rules for the SDK's part:

- **Other providers' messages** - a message without `c.i` belongs to the app or to another push provider. The SDK leaves it alone: it does not show it, record it or change it.
- **Silent pushes** - a Countly message without a title and a text is not shown. It is handed to the app, which may act on its data.
- **Consent** - without "push" consent, Countly messages are not shown. The SDK keeps the consent state in storage that it can read before init, so that it can decide even when the message itself started the app.
- **Content** - the notification shows the title and the text; the media as a large picture (see Rich Push / Media Attachments); the buttons, at most 2, in payload order; the sound, where the platform lets the SDK choose it ("default" means the system's default sound, any other value names a sound bundled in the app); the badge number, where the platform shows one; and the large icon (`c.li` on FCM and HMS, `icon` on Web Push), where the platform has one. On Web Push, `requireInteraction` asks the browser to keep the notification on screen until the user acts on it.
- **Replacing** - a newer message replaces the notification of an older one only when both have the same collapse key: `c.ck` on FCM and HMS, which the SDK uses as the notification's tag, and `tag` on Web Push. APNs does this by itself, as the server sends the key in the `apns-collapse-id` header. Without a collapse key, every delivery is shown on its own, even when a recurring campaign sends the same message ID again. A message whose display was delayed, for example by a media download, does not replace a newer message with the same key that is already shown.
- **Foreground** - a message that arrives while the app is in the foreground is shown too: as a system notification, or as an in-app dialog with the same title, text, media and buttons, where the SDK chooses that. The app can turn this off (**disableAutomaticDisplay**) and present the message itself.
- **Button sets** - where buttons must be registered with the system before a notification can use them (APNs notification categories), the SDK registers a set for each message and adds it to the sets the app has registered. It never removes the app's own sets.

### Actioned Events

When the user taps the body of a Countly notification, or one of its buttons, the SDK records an internal event with the key `[CLY]_push_action` and a count of 1. The server ignores the event when the count is anything else.

**Event segmentation:**

- `"i"` - the message ID from `c.i`: the 24-character hexadecimal string. The server ignores the event without it.
- `"b"` - the tapped part, as a number: `0` for the body, `1` for the first button, `2` for the second.
- `"p"` - the platform key of the push service that delivered the message:

  - `"a"` - FCM
  - `"h"` - HMS
  - `"i"` - APNs, on every Apple platform, macOS and visionOS included
  - `"w"` - Web Push

  The server counts clicks per platform with this key. With any other value, the click is counted only in the campaign's total.

Rules for recording:

- Each tap is recorded once, before anything is opened. It is also recorded when the link is refused, or when the app's handler takes the link over.
- Receiving a notification and dismissing it are not actions.
- A tap that happens before the SDK is initialized (because the tap started the app) is stored, with its time, and recorded at init. Every such tap is kept, not only the last one.
- Recording requires "push" consent. A stored tap is recorded only if the consent is given at that time.

### Action and URL Handling

A tap on the body opens `c.l`. A tap on a button opens the link of that button in `c.b` (button 1 is the first entry). For every tap, the SDK:

1. Records the action event (see Actioned Events).
2. Removes the tapped notification from the notification list, also after a button tap; many systems remove a notification by themselves only when its body is tapped.
3. Passes the link to the app's handler, if one is set (**setNotificationActionHandler**). If the handler returns true, the SDK stops here.
4. Refuses links with a dangerous scheme (**setAllowedLinkSchemes**) and, where taps start components through intents, targets that are not allowed (**setAllowedIntentTargets**).
5. Opens the link with the platform's standard mechanism: web links in the browser, the app's own deep links in the app. Without a link, the SDK brings the app to the foreground (browsers: an open page of the site, or the site in a new window).

The SDK passes the message data along only to a screen of the app itself. Another app that the link opens never receives it.

### Rich Push / Media Attachments

When a message has a media URL (`c.m` on FCM, HMS and Web Push, `c.a` on APNs), the notification shows it:

- **FCM and HMS** - the SDK downloads the image and shows it as the notification's large picture. The download uses a 15-second connect and read timeout and up to 3 attempts. A large image is scaled down before it is shown (for example to 1,024 pixels on the longest side), so that decoding it cannot run out of memory on older devices.
- **APNs** - the SDK's notification service extension downloads the file and attaches it. The system gives the extension about 30 seconds; the SDK delivers the notification before that time runs out, without the media if necessary.
- **Web Push** - the service worker passes the URL to the browser as the notification's image, and the browser downloads it.

If the media cannot be downloaded or decoded, the notification is still shown, without it. The large icon (`c.li`) follows the same rules.

### Token Lifecycle

The SDK sends the token (see Networking and Params) when all of these hold:

- "push" consent is given;
- the user allows the app to show notifications, unless **setSendPushTokenAlways** is enabled;
- the SDK has a token.

It sends it:

- at every start of the app, and at every new session in browsers. The server ignores a token it already has for the user, and sending it again repairs a token the server has dropped;
- when the push service gives a new token;
- when the user grants the permission;
- when "push" consent is given;
- right after a device ID change without merge, for the new user;
- right after the server URL or the app key changes, because the new server or app doesn't have it.

It sends an empty token, which takes the token away from the user on the server:

- when "push" consent is removed (see Consent);
- when the user took the permission back in the system settings. The SDK notices this at the next start (browsers: the next page load) and clears the token once;
- before a device ID change without merge, under the leaving user's device ID;
- when the app calls **clearPushNotificationToken**.

Device ID changes:

- **With merge** - the SDK sends nothing. The server moves the token to the new device ID together with the rest of the profile.
- **Without merge**, and when the stored device ID is cleared at init - before switching, the SDK sends an empty token under the leaving user's device ID. After switching, it sends the token for the new user, once that user's consent and permission allow it. The consent removal that comes with the change does not clear the token a second time.
- **Offline mode** - entering it at runtime counts as a change without merge. When the SDK leaves offline mode, a queued token request gets the real device ID like every other queued request (see Device ID Management).

### Networking and Params

The token is sent to the server in a **token request** to the **"/i"** endpoint, separate from the session requests. The token request goes into the request queue right away, like any other request, without a timer: the queue sends requests one at a time and in order, so the server has handled the begin_session request before it gets the token. A timer would lose the token when the app closes before the timer fires.

- [API Reference](https://api.count.ly/api/core/bulk/ingestion)

**Token Request**

An FCM token:

```text
curl --request POST \
  --url 'https://YOUR_SERVER/i' \
  --data 'token_session=1' \
  --data 'android_token=PUSH_TOKEN' \
  --data 'token_provider=FCM'
```

An APNs token:

```text
curl --request POST \
  --url 'https://YOUR_SERVER/i' \
  --data 'token_session=1' \
  --data 'ios_token=APNS_TOKEN_IN_HEX' \
  --data 'test_mode=0'
```

**Token request parameters:**

- `token_session=1` - marks the request as a token request.
- FCM - `android_token` with the token, and `token_provider=FCM`.
- HMS - `android_token` with the token, and `token_provider=HMS`.
- APNs - `ios_token` with the token as lowercase hexadecimal text, and `test_mode`: `0`, `1` or `2`, always present (see setTestMode).
- Web Push - `web_token` with the browser's push subscription as a JSON string, and `token_provider=WEB`.

No other push parameters are needed. A `locale` parameter, for example, is not read here; the user's language comes from the metrics sent with the session.

**Clearing a token:** To take the token away from the user, the SDK sends the same request with an empty token value (`android_token=`, `ios_token=` together with its `test_mode`, or `web_token=`), keeping `token_provider`. Servers from 26.10 on remove the stored token. Older servers ignore an empty token; there, the token goes away only when the push service reports it as invalid on a later send, or when another user registers the same token. The SDK sends an empty value, never a placeholder word such as `BLACKLISTED`: the server treats that word as empty for FCM, HMS and Web Push tokens, but not for APNs.

### Browser SDKs

Browser SDKs use Web Push, and a service worker of the SDK does the work that the system and the messaging service do on apps:

- **Setup** - the site serves the SDK's service worker file (by default `/countly_sw.js`) over HTTPS, and the SDK is given the VAPID public key from the app's push settings on the server. The site can also import the worker into its own worker. The worker ignores pushes and clicks without a Countly message ID, so that other providers keep working.
- **Permission** - **askForNotificationPermission** must run from a user gesture. It subscribes the browser with the VAPID key and sends the subscription as the token. On later page loads, when permission is already granted, the SDK checks the subscription without asking and registers it for the current user, once per session.
- **Opt-out** - **clearPushNotificationToken** (the "disable" call) also unsubscribes the browser and remembers the opt-out, because the browser keeps the permission and the next page would otherwise subscribe again. Only a new permission request lifts it. Removing the "push" consent unsubscribes and clears the token too, but is not remembered as an opt-out.
- **Visible pushes only** - browsers require every push to show a notification, so silent pushes are not possible.
- **Taps** - the worker opens only http and https links. It hands the tap to an open page of the site, which records the action and sends it at once, because the page usually navigates away. When no page is open, the worker keeps the tap in its own persistent storage and records it itself, or hands it to the next page that loads. Each tap is recorded once.
- **Listener** - instead of an action handler, browser SDKs offer a listener that is told when a Countly notification is received, clicked or closed. It cannot stop the navigation. "Closed" is best effort, because many browsers and systems don't report dismissals.
- **Subscription changes** - when the browser replaces the subscription, the worker tells the page, and the SDK registers the new one.

### Storage

The SDK stores, persistently:

- the push service in use, and the last token it sent together with the device ID it was sent for. The SDK uses them to ignore the same token reported twice within 60 seconds and to clear the token for a leaving user. They never stop the send at every start, which repairs a token the server has dropped;
- whether the user allowed notifications at the last check, so that it can notice when the permission is taken back;
- the "push" consent state, readable before init, so that a message that starts the app can be handled;
- taps that happened before init, with their time, until they are recorded;
- in browser SDKs: the subscription's endpoint, the VAPID key and worker scope it was made with, and the opt-out flag. The worker keeps the taps that wait to be recorded in its own storage (IndexedDB).

### Consent

The feature depends on the "push" consent. Asking for permission, sending the token, showing Countly messages and recording taps all require it. SDKs without push still treat a `[CLY]_push_action` event recorded through them as part of the "push" feature.

- **Consent given** - the SDK gets the token and sends it, if the permission allows it.
- **Consent removed** - the SDK sends an empty token (see Clearing a token) and stops showing Countly messages. It clears the token itself because servers from 26.01 on do not remove it when the consent changes; servers up to 25.03 also remove it through the consent change. It does not unregister the app from the push service: that registration (APNs, FCM, HMS) is shared with the app's other push providers. Browser SDKs unsubscribe the subscription that they made, which is Countly's own.
