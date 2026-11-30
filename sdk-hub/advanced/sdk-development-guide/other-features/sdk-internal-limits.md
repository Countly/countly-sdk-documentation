---
title: "SDK Development Guide > Other Features > SDK Internal Limits"
id: 360037753291
url: https://support.countly.com/hc/en-us/articles/360037753291-SDK-Development-Guide
section: "Advanced"
edited_at: 2026-11-30T13:40:31Z
page: ../../sdk-development-guide.md
---

### SDK Internal Limits

The SDK limits the size of the data it records, so that a mistake in an app cannot produce oversized requests. The developer can change each limit in the config, for example `CountlyConfig.sdkInternalLimits.setMaxKeyLength(value: int)`, and the server can override it with the SDK Behavior Settings key named next to it.

The SDK should have the following limits:

- "**maxKeyLength**" - 128 chars (server key "lkl")

Limits the maximum size of all string keys.
"Keys" include:
- event names
- view names
- custom trace key name (APM)
- network trace key name (APM)
- custom metric key (APM)
- segmentation key (for all features)
- custom user property
- custom user property keys that are used for property modifiers (mul, push, pull, set, increment, etc)

- "**maxValueSize**" - 256 chars (server key "lvs")

Limits the size of all values in our key-value pairs.
"Value" fields include:
- segmentation value in case of strings (for all features)
- custom user property string value
- user profile named key (username, email, etc) string values. Except the "picture" and "picturePath" fields, which have their own limit, "maxValueSizePicture" (see below)
- custom user property modifier string values. For example, for modifiers like "push," "pull," "setOnce", etc.
- breadcrumb text
- manual feedback widget reporting fields (reported as an event)
- rating widget response (reported as an event)

- "**maxValueSizePicture**" - 4096 chars (no server key)

Limits the user profile's "picture" URL and "picturePath" values, which are often longer than other values. The developer can change it with `setMaxValueSizePicture`; the server can't override it.

- "**maxSegmentationValues**" - 100 developer-supplied entries (server key "lsv")

Max amount of custom (dev-provided) segmentation in:

- Event segmentation

- View segmentation

- Global view segmentation

- Custom (Global) crash segmentation

- Crash segmentation

- Custom APM Metrics

- Custom user properties sent in one profile update

When there are more entries, the SDK keeps entries up to the limit and drops the rest with a warning that names the dropped keys. Where the platform's map type keeps the order in which the entries were added, the first ones are kept.

- "**maxBreadcrumbCount**" - 100 entries (server key "lbc")

Maximum amount of breadcrumbs that can be recorded before the oldest one is deleted

- "**maxStackTraceLinesPerThread**" - default value of 30 (server key "ltlpt")

limits how many stack trace lines would be recorded per thread

- "**maxStackTraceLineLength**" - default value of 200 (server key "ltl")

limits how many characters are allowed per stack trace line. This also limits the crash message length.

Besides these 2 crash limits, there is an internal one that can't be changed: "maxStackTraceThreadCount", at most 50 recorded threads, as a sanity check. Where a stack trace comes as one string, the SDK splits it into lines and applies the limits to each, so a report has at most 50 × 30 = 1,500 lines. The whole stack trace is also capped at 20,000 characters (see Crash Reporting).

No limits are applied to native crash reports, such as PLCrashReporter reports on iOS and native (NDK) crash dumps on Android.

Rules for all limits:

- **Invalid values** - a value below 1 is ignored with a warning. From the config, the default stays; from the server, it counts as a missing setting, so the developer's value (or the default) applies (see SDK Behavior Settings). It is never raised to 1 or used as given.
- **Cutting** - a string over its limit is cut to the limit, and a warning is logged. Values that are not strings (numbers, booleans) are not changed.
- **Order** - limits are applied when the data is recorded, before it is queued. A limit changed later by the server applies to data recorded from then on.
- **Internal data** - the SDK's own keys and values (for example "[CLY]_" event keys and the reserved segmentation of internal events) are not cut, so that the server can read them.
