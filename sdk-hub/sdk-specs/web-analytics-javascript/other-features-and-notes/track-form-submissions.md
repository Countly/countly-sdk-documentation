---
title: "Web analytics (JavaScript) > Other Features and Notes > Track Form Submissions"
id: 360037441932
url: https://support.countly.com/hc/en-us/articles/360037441932-Web-analytics-JavaScript
section: "SDK Specs"
edited_at: 2026-12-03T06:39:45Z
page: ../../web-analytics-javascript.md
---

### Track Form Submissions

This method will automatically track form submissions and collect form data. It will then report the values of the form's fields as an event with the **formSubmit** key, together with the form's id, name, action and method and the current view.

The SDK leaves sensitive data out of this event. It never records password fields, also ones the visitor revealed as text, fields whose `autocomplete` attribute marks a password, a one-time code or payment card data (`cc-` values), and values that contain a payment card number. Fields named or labelled like secrets, payment card, bank or identity data (for example password, pin, cvv, iban, ssn, passport or token), and values shaped like a social security number (such as 123-45-6789, or any nine digits), are left out unless the field has the **cly_form_allow** class. To leave out a field, or all fields inside an element, add the **cly_user_ignore** class to it.

All forms will automatically be tracked by default for the entire page, but you may provide the parent node as a parameter for which to track forms.

The second parameter controls whether to collect hidden inputs or not. Hidden inputs are not collected by default.

**Asynchronous**

```javascript
//will not collect hidden inputs
Countly.q.push(['track_forms']);

//will collect hidden inputs
Countly.q.push(['track_forms', null, true]);
```

**Synchronous**

```javascript
//will not collect hidden inputs
Countly.track_forms();

//will collect hidden inputs
Countly.track_forms(null, true);
```

To record form submissions without the values of the fields, set `track_form_values` to false during init. The event then carries only the form's id, name, action and method and the view.

**Asynchronous**

```javascript
Countly.track_form_values = false;

// Initialize the SDK
```

**Synchronous**

```javascript
Countly.init({
  app_key: "YOUR_APP_KEY",
  url: "https://your.server.ly",
  track_form_values: false
});
```
