---
title: "Web analytics (JavaScript) > Push Notifications"
id: 360037441932
url: https://support.countly.com/hc/en-us/articles/360037441932-Web-analytics-JavaScript
section: "SDK Specs"
edited_at: 2026-12-03T06:39:45Z
page: ../web-analytics-javascript.md
---

## Push Notifications

Countly gives you the ability to send push notifications to the visitors of your website with the Web SDK integration. Visitors who allowed notifications receive them from their browser, also while your site is not open. For more information on how to best use this feature you can check [this](https://support.countly.com/hc/en-us/articles/26412512035484) article.

> [!NOTE]
> Web push needs a Countly server with web push support (Countly 26.10 or later, set up in the new dashboard), and your site must be served over HTTPS (or from `localhost` while testing).

### Integration

Web push works through a service worker, a script the browser runs in the background to receive notifications and handle clicks on them. The SDK comes with Countly's service worker, `countly_sw.js`, which you serve from your own site:

1. Take `lib/countly_sw.js` of the SDK version your pages use, from the `countly-sdk-web` npm package or from the SDK's [GitHub repository](https://github.com/Countly/countly-sdk-web/tree/master/lib), and serve it from your site's root, for example as `https://yourdomain.com/countly_sw.js`. Browsers accept a service worker only from the same origin as your pages.
2. Replace the file with the new version's copy whenever you upgrade the SDK. With `debug` enabled, the SDK warns in the console when the service worker's version is not its own.
3. Copy your application's VAPID public key from your dashboard (see [Setting up Credentials](../web-analytics-javascript.md#setting-up-credentials)) and give it to the SDK during init with `push_vapid_public_key`.

**Asynchronous**

```javascript
Countly.app_key = "YOUR_APP_KEY";
Countly.url = "https://yourdomain.com";
Countly.push_vapid_public_key = "YOUR_VAPID_PUBLIC_KEY";
// where you serve the service worker, "/countly_sw.js" by default
Countly.push_service_worker_path = "/countly_sw.js";

// Initialize the SDK
```

**Synchronous**

```javascript
Countly.init({
  app_key: "YOUR_APP_KEY",
  url: "https://yourdomain.com",
  push_vapid_public_key: "YOUR_VAPID_PUBLIC_KEY",
  // where you serve the service worker, "/countly_sw.js" by default
  push_service_worker_path: "/countly_sw.js"
});
```

The SDK registers the service worker under a scope of its own, the `countly-push/` folder next to the file (`/countly-push/` for `/countly_sw.js`), so it never replaces your site's own service worker. Do not put pages of your site in that folder. If you serve the file from another path or under another name, give its path with `push_service_worker_path`. A file name without "countly" or "push" in it stays clear of ad blocker rules, which already block the service worker files of other push providers by name.

### Enabling Push

Ask the visitor for permission and subscribe them by calling `enable_push_notifications`, for example when they click a button. Browsers show the permission prompt only in response to a user action, so call it directly in the click handler, not through `Countly.q`, after a timer or after another asynchronous step. With asynchronous loading, the method exists only once the SDK has loaded, so enable your button then.

```javascript
document.getElementById("enable-push").addEventListener("click", function () {
  Countly.enable_push_notifications().then(function (result) {
    if (result.subscribed) {
      console.log("Subscribed to push notifications");
    } else {
      console.log("Push notifications are not enabled:", result.reason, result.error);
    }
  });
});
```

The returned promise resolves with an object. `subscribed` is true when the visitor is subscribed, and `endpoint` then holds the browser's push address. Otherwise `reason` tells why:

- `"unsupported"` - the browser does not support web push here
- `"no_consent"` - the `push` consent is not given
- `"missing_vapid_key"` or `"invalid_vapid_key"` - no VAPID public key was given, or it is not a valid key
- `"denied"` or `"default"` - the visitor refused or dismissed the permission prompt
- `"service_worker_conflict"` - another service worker file is registered for the scope
- `"service_worker_redundant"` or `"service_worker_missing"` - the service worker failed to install, or the registration you gave has no service worker
- `"timeout"` - the browser did not finish subscribing within `push_subscribe_timeout` (30000 milliseconds by default), so you can try again later
- `"subscription_conflict"` - another push provider's subscription uses the scope
- `"disabled"` - `disable_push_notifications` was called while subscribing
- `"error"` - anything else, and `error` then names the error, for example `"AbortError: Registration failed - push service error"`

If the visitor refused, browsers do not let the page ask again. The visitor then has to allow notifications for your site in the browser's settings.

You need to call `enable_push_notifications` only once for each visitor. On later page loads the SDK keeps the subscription up to date by itself while the visitor allows notifications: it registers the visitor without a prompt and sends the push token again when needed, once per session with `track_sessions` and otherwise once per page load. For this, the browser also checks for a newer `countly_sw.js` on each page load of a subscribed visitor, which is one small request to your site. To turn the automatic registration off, set `push_auto_register` to false during init and call `enable_push_notifications` yourself.

### Disabling Push

To unsubscribe the visitor, call `disable_push_notifications`. It works without consent, and its promise resolves with `unsubscribed` and, when that failed, a `reason` and an `error`. The SDK remembers this choice across page loads, so the automatic registration does not subscribe the visitor again; only a new `enable_push_notifications` call does. With `storage: "none"`, the choice holds only for the current page.

**Asynchronous**

```javascript
Countly.q.push(['disable_push_notifications']);
```

**Synchronous**

```javascript
Countly.disable_push_notifications().then(function (result) {
  console.log("Unsubscribed:", result.unsubscribed);
});
```

`opt_out` also takes Countly's push subscription off the browser. After `opt_in`, call `enable_push_notifications` to subscribe the visitor again.

### Deep Links

When a visitor clicks a notification or one of its buttons, the browser opens the URL you gave to that notification or button on the dashboard. Only `http` and `https` URLs are opened, and the click is recorded in any case. If a tab of your site already shows that URL, Countly's service worker brings it to the front instead of opening another one. A notification without a URL opens nothing.

### Handling Push Callbacks

The SDK records notification clicks by itself, as `[CLY]_push_action` events. To act on notifications in your own code, set a listener with the `push_notification_listener` init option or with `set_push_notification_listener`:

**Asynchronous**

```javascript
Countly.push_notification_listener = function (event) {
  if (event.type === "clicked") {
    console.log("Notification clicked:", event.title, event.url, event.payload);
  }
};

// Initialize the SDK
```

**Synchronous**

```javascript
Countly.init({
  app_key: "YOUR_APP_KEY",
  url: "https://yourdomain.com",
  push_vapid_public_key: "YOUR_VAPID_PUBLIC_KEY",
  push_notification_listener: function (event) {
    if (event.type === "clicked") {
      console.log("Notification clicked:", event.title, event.url, event.payload);
    }
  }
});

// or set it later
Countly.set_push_notification_listener(function (event) {
  console.log(event.type, event.messageId);
});
```

The listener gets an object with these properties:

- `type` - `"received"` when the notification was shown, `"clicked"` when the visitor clicked it, `"closed"` when it was dismissed
- `messageId`, `title`, `message` - the message's ID, title and text
- `url` - for a click, the URL of what was clicked, otherwise the notification's URL
- `buttons` - the notification's buttons, each with a `title` and a `url`
- `buttonIndex`, `buttonTitle` - for a click, 0 and an empty title when the notification itself was clicked, 1 or 2 and the button's title for a button
- `payload` - the whole message as your server sent it, including the custom data you added to it

"received" and "closed" reach every open page of your site, and "clicked" reaches one page. A click made while no page of your site was open is recorded by the service worker and reported to the listener of the next page that opens. Whether "closed" is reported depends on the browser and the operating system: some do not report it, and some report it together with a click.

Call `record_push_action(messageId, buttonIndex)` only if you show Countly's notifications with your own service worker code instead of `countly_sw.js`. With `countly_sw.js` the clicks are already recorded, and calling it as well counts them twice.

### Using Your Own Service Worker

If your site already runs a service worker, or another push provider manages your site's service worker registrations, you can import `countly_sw.js` into your own service worker instead of serving it on its own. Serve a copy of `countly_sw.js` of the SDK version your pages use, import it in your service worker, and pass your service worker's registration to the SDK with `push_service_worker_registration`:

**Service worker**

```javascript
// your service worker, for example /sw.js

// optional, before the import: keep full control of install and activate
// (otherwise the import calls skipWaiting() on install and clients.claim() on activate)
self.COUNTLY_PUSH_LIFECYCLE = false;

// a copy of countly_sw.js that your site serves, of the SDK version your pages use
importScripts("/js/sw-addon-26.8.0.js");

// your own handlers follow; leave Countly's pushes to the imported code
self.addEventListener("push", function (event) {
  var payload = event.data ? event.data.json() : {};
  if (payload.c && payload.c.i) {
    return;
  }
  // show your own notification here
});
```

**Page**

```javascript
navigator.serviceWorker.register("/sw.js").then(function (registration) {
  Countly.init({
    app_key: "YOUR_APP_KEY",
    url: "https://yourdomain.com",
    push_vapid_public_key: "YOUR_VAPID_PUBLIC_KEY",
    push_service_worker_registration: registration
  });
});
```

The imported code handles only Countly's notifications. Before the import you can also set `self.COUNTLY_PUSH_DEBUG = true` to log every push, click and close while debugging, and `self.COUNTLY_PUSH_PERSIST = false` if your pages use `storage: "none"`. You can find a complete example in [example_custom_sw.js](https://github.com/Countly/countly-sdk-web/blob/master/examples/example_custom_sw.js).

### Setting up Credentials

Web push uses VAPID keys instead of the credentials of mobile push services. Generate a VAPID key pair for your application under Web Push (VAPID) in the push settings on your Countly dashboard, download the keys and keep them safe, then copy the public key into `push_vapid_public_key`. The private key stays on your Countly server.

> [!WARNING]
> If you generate new VAPID keys, put the new public key in `push_vapid_public_key` at the same time. Visitors who allowed notifications are moved to the new key when they next visit your site, and those who do not come back stop receiving notifications.

### Consent

If consent is required, web push needs the `push` consent. Without it, `enable_push_notifications` resolves with reason `"no_consent"` and clicks are not recorded; clicks made in the meantime are recorded once the consent is given. Removing the consent takes Countly's push subscription off the browser. `disable_push_notifications` works without consent.

### Browser Support and Limitations

- On iPhone and iPad (iOS and iPadOS 16.4 and later), web push works only in a web app that the visitor added to their Home Screen. In Safari itself, `enable_push_notifications` resolves with reason `"unsupported"`.
- Safari shows no notification buttons, and desktop Firefox shows them from version 152 on.
- Web push is not available in sandboxed iframes without `allow-same-origin`, in some private windows, or in webviews without service worker support. There the push methods resolve with reason `"unsupported"`, and the rest of the SDK keeps working.
- A device ID change without merge moves the browser's push subscription from the previous user to the new one, so on a shared computer the previous user's notifications stop arriving. A change with merge keeps the subscription with the user.
- Use one Countly app with push per service worker scope. If two apps on your site use push, give each its own `push_service_worker_scope`, for example `/countly-push-other/`. Do the same for an app that does not use push but gets the `push` consent and loses it later, for example through a cookie banner that removes all consents: removing the consent there takes away the subscription of the app that uses push.
