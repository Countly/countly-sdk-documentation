---
title: "SDK Development Guide > Conventions"
id: 360037753291
url: https://support.countly.com/hc/en-us/articles/360037753291-SDK-Development-Guide
section: "Advanced"
edited_at: 2026-11-30T13:40:31Z
page: ../sdk-development-guide.md
---

## Conventions

These rules apply to every method and feature in this guide. The feature sections state only what differs from them.

- **Method descriptions** - each method shows its signature, then its valid values when they need more than the rules below, then its logic. A config method is an option of the config object (see Init Configuration); an instance method is a call on an initialized SDK. Function and argument names are examples (see General SDK Structure Overview).
- **Required values** - the main value of a call must be valid: a key, name, ID or URL is a non-null, non-empty string, and the exception, callback, list or map that a method records, sets or registers is not null. A call with an invalid required value is ignored with a warning; a method that returns a value then returns null, or the platform's empty value. No public method throws. The server URL and the app key are the exception: a missing or invalid one is an error, because the SDK can't work without it (see Log Levels).
- **Optional values** - other parameters, such as segmentation maps and callbacks passed to a call, may be null, which means "not given". In a list of keys or names, an invalid item is ignored with a warning, and the other items are used.
- **Segmentation values** - segmentation and similar maps accept strings, numbers, booleans and arrays of those. Other value types are removed with a warning. The internal limits apply (see SDK Internal Limits).
- **Consent** - while consent is required, a feature's calls need that feature's consent, named in its Consent part. Without it, a call is ignored with a log, and a callback it was given gets an error.
- **Offline mode** - data recorded in offline mode is queued under a placeholder device ID and sent when offline mode ends. Calls that need an answer from the server, such as downloads, content and feedback widgets, don't run, and a callback they were given gets an error. Methods that differ say so (see Device ID Management).
- **Before init and after halt** - calls follow the rule for calls before init (see Initialization in General SDK Structure Overview).
- **Bridge SDKs** - an SDK that wraps a native SDK offers the same calls and passes them on (see Bridge SDKs in SDK Specifics).
- **Request examples** - every request is a POST with its parameters in the body (see Using GET or POST). The curl examples show only the request's own parameters: each request also carries the base request parameters (see Making Requests) and, when a salt is set, the checksum. curl sends `--data` as an "application/x-www-form-urlencoded" POST by itself.
