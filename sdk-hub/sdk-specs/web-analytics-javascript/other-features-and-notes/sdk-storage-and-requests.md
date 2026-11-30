---
title: "Web analytics (JavaScript) > Other Features and Notes > SDK Storage and Requests"
id: 360037441932
url: https://support.countly.com/hc/en-us/articles/360037441932-Web-analytics-JavaScript
section: "SDK Specs"
edited_at: 2026-11-30T13:08:56Z
page: ../../web-analytics-javascript.md
---

### SDK Storage and Requests

Countly Web SDK stores various information like device ID, request queue, session information and more in your device. This helps Countly to provide data consistency and enable convenience methods like offline mode.

The default storage location of user-specific data is your browser’s local storage. Information stored here is persistent, and as long as it was not erased or overwritten, it will stay on your device indefinitely. However, Countly allows you to change this behavior by selecting persistent cookies as the main storage option, by providing your own storage, or by choosing not to store any data at all, depending on your needs. These storage options are mutually exclusive, meaning only one option can be selected at a given time.

If cookies were selected as the main storage medium, persistent cookies have an expiration date (30 days after the value was last written) and the information stored in them would be rendered obsolete after a while. Lastly, if you decide not to store any information, all information will stay in memory and would be gone when the page is closed.

While a page is open and sending works, the events and requests it has not sent yet are kept in its tab's session storage, also when cookies are the main storage. Requests that cannot be sent for now, for example in offline mode or after a failed request, and the requests of a page that is being left wait in local storage. A tab of your site that is in front sends them before its own requests, oldest first, so each request is sent once even when several tabs of your site are open. With "none" or your own storage, the SDK keeps its queues in memory or in that storage instead.

These options can be selected during the initialization:

**Asynchronous**

```javascript
//possible options are "localstorage", "cookie", "none" or your own storage object
Countly.storage = "localstorage";
```

**Synchronous**

```javascript
//possible options are "localstorage", "cookie", "none" or your own storage object
Countly.init({
  app_key:"YOUR_APP_KEY",
  url: "https://try.count.ly",
  storage: "localstorage"
});
```
