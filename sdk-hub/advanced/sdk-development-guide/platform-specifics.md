---
title: "SDK Development Guide > Platform Specifics"
id: 360037753291
url: https://support.countly.com/hc/en-us/articles/360037753291-SDK-Development-Guide
section: "Advanced"
edited_at: 2026-11-30T13:40:31Z
page: ../sdk-development-guide.md
---

## Platform Specifics

Most platform rules live with the feature they belong to. This section holds the platform features that have no feature section of their own, and points to the platform rules that are described elsewhere.

Platform rules elsewhere in this guide:

- **App SDKs** - app lifecycle and automatic sessions (Sessions), automatic views (View Tracking), native crashes (Crash Reporting), web view UI (Init Configuration), console logs in production builds (Logging), app crawlers (Bot/Crawler Detection), notification display, intent targets and notification service extensions (Push Notifications).
- **Server SDKs** - manual sessions only (Sessions), the two ways to close (Closing the SDK in General SDK Structure Overview), sending the queue before the process ends (Backoff Mechanism), and Backend Mode.
- **Browser SDKs** - calls before init (General SDK Structure Overview), request storage across tabs (SDK Storage and Requests), bots and prerendered pages (Bot/Crawler Detection), sessions across page loads (Sessions), the device ID from the page URL (Device ID Management), Web Push through a service worker (Push Notifications), messages from content and widgets through postMessage (Content Zone, User Feedback), and Heatmaps.

### Browser SDKs

#### Link Tracking

Link tracking shows which links visitors click, for example to see how many leave the site through a partner link.

```text
CountlyInstance.trackLinks(parent?: Element)
```

**Valid values:** parent: the element whose links are tracked. Optional; the whole document when not given.

**Logic:** Records a "linkClick" event when the visitor clicks a link.

- Listens to clicks on the parent element, or on the whole document, and finds the closest link (an "a" element) around the clicked element. Clicks outside links are ignored
- Segmentation: "href" (the link's address), "text" (its visible text), "id" (its element ID) and "view" (the page, the same value a view of that page gets as its name, see View Tracking). Internal limits apply to them
- Needs the "clicks" consent at the moment of the click, not the "events" consent
- The key has no "[CLY]_" prefix, so the server shows the event with the app's custom events, and the behavior settings filters for custom events apply to it
- The event queue is stored on every change, so a click that leaves the site before the next heartbeat is sent with the next page load of the site

#### Form Tracking

A browser SDK can record form submissions, and it can fill the user profile from the forms visitors submit.

```text
CountlyInstance.trackForms(parent?: Element, trackHidden?: boolean)
CountlyInstance.collectFromForms(parent?: Element, useCustom?: boolean)
```

**trackForms** - records a "formSubmit" event when a form inside the parent element (or the whole document) is submitted:

- Segmentation: the form's "id", "name", "action" and "method", and one "input:\<name>" key per field with the field's value (several values are joined with ", "). Internal limits apply to them
- Hidden fields are recorded only with trackHidden. Password fields, and fields marked to be ignored (the class cly_user_ignore, on the field or on an element around it), are never read
- Needs the "forms" consent at the moment of the submission, not the "events" consent
- The key has no "[CLY]_" prefix, so the server shows the event with the custom events, and the behavior settings filters for custom events apply to it

**collectFromForms** - fills user profile fields from a submitted form:

- It recognizes the email, username, phone and organization fields by their type, name, ID or label, and takes a field with the class cly_user_\<key> as that profile key
- Password fields and fields marked to be ignored are never read
- The values are saved as user profile changes (see User Profiles); with useCustom, as custom properties
- Needs the "users" consent

#### Ignoring Visitors

Some visits should create no data at all. A browser SDK decides this at init, before it records anything, and then creates no requests for the whole page load:

- **Bots and crawlers** - detected from the user agent (see Bot/Crawler Detection). On by default (`ignore_bots`).
- **Prerendered pages** - pages the browser prepares in advance, which the visitor may never see. On by default (`ignore_prefetch`).
- **Visitors the site excludes** - the developer can mark the current visitor as ignored in the init config (`ignore_visitor`), for example for the site's own staff or for test traffic.

Letting a visitor opt out of tracking is done with consent (see User Consent), not with a separate opt-out switch: consent gives the visitor a choice per feature, and the server learns the state.

#### Storage Modes

A browser offers several places to keep data, and some sites can't or won't use all of them. A browser SDK lets the developer choose in the init config where it keeps its data: the request and event queues, the device ID, the stored behavior settings and the other feature data.

- **default** - localStorage, and cookies where localStorage is not available.
- **localstorage** - localStorage only. Where it is not available, nothing is stored.
- **cookie** - cookies only. They are kept for 30 days.
- **none** - nothing is stored, and the SDK works in memory only. A device ID that the developer doesn't provide is generated again on every page load, and requests that were not sent before the page is left are lost.
- **A storage object** - the developer passes an object with getItem, setItem and removeItem, for environments without browser storage or with their own storage rules.

Rules for all modes:

- Every key starts with the app key, and with the developer's namespace when one is set, so that several Countly setups on one site don't read each other's data.
- When the chosen storage fails, the SDK logs it, counts it in the health check (log code w502 when it falls back to cookies, e501 when a write fails), and keeps working in memory.
- The mode is read once, at init.
