---
title: "Web analytics (JavaScript) (24.11.X) > Other Features and Notes > Opt In / Opt Out"
id: 18319247815196
url: https://support.countly.com/hc/en-us/articles/18319247815196-Web-analytics-JavaScript-24-11-X
section: "SDK Archive"
edited_at: 2026-11-03T19:15:34Z
page: ../../web-analytics-javascript-24-11-x.md
---

### Opt In / Opt Out

The Countly SDK will always be opt in by default, meaning all tracking is enabled, but you may easily disable all tracking by selecting the **opt_out** method. It will persistently save settings to prevent tracking after page reloads. Then if you want to opt in again you can use **opt_in** method to resume tracking at next page load.

**Asynchronous**

```javascript
// to stop tracking user data at next page load
Countly.q.push(['opt_out']);

// to resume tracking user data at next page load
Countly.q.push(['opt_in']);
```

**Synchronous**

```javascript
// to stop tracking user data at next page load
Countly.opt_out();

// to resume tracking user data at next page load
Countly.opt_in();
```

Disabling tracking for specific users with these methods can be sufficient for testing or situations where you decide to not track a specific user's information from now on. However, should you desire more granular feature control, checkout the [User Consent](https://support.countly.com/hc/en-us/articles/4409195031577#h_01HABTQ439V9NNDDCW31XG086F) section.

> [!NOTE]
> If you would like to have opt out selected by default, combine these methods with the initial setting **ignore_visitor** on the Countly init object.
