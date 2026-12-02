---
title: "A Deeper Look at SDK Concepts > SDK Internal Limits"
id: 9290669873305
url: https://support.countly.com/hc/en-us/articles/9290669873305-A-Deeper-Look-at-SDK-Concepts
section: "Advanced"
edited_at: 2026-12-01T16:19:35Z
page: ../a-deeper-look-at-sdk-concepts.md
---

## SDK Internal Limits

Countly SDKs have internal limits to prevent users from unintentionally sending large amounts of data to the server. If these limits are exceeded, the data will be truncated to keep it within the limit. Below, you can see these limits and which data they affect.

### Key Length

It is 128 characters maximum by default.

SDKs limit the maximum size of all user-set keys:

- Event names and Event segmentation keys

- View names and View segmentation keys

- Custom APM and network trace keys

- Custom APM trace metric keys

- Custom Crash segmentation keys

- Global View and Crash segmentation keys

- Custom User Property keys

- Custom User Property keys used in modifications (with mul, push, pull, set, increment, etc)

### Value Size

It is 256 characters maximum by default.

SDKs limit the size of all user-set string segmentation (or their equivalent) values:

- Event and View segmentation values

- Custom Crash segmentation values

- Custom APM trace metric values

- Global View and Crash segmentation values

- Custom User Property values

- Custom User Property values used in modifications (with mul, push, pull, set, increment, etc)

- User Profile named key (username, email, etc) values (except the "picture" field, which has a limit of 4096 chars)

- Breadcrumb value

- Manual Feedback and Rating Widgets reporting fields

### Segmentation Value Count

It is 100 developer-provided entries maximum by default.

SDKs limit the amount of user-set segmentation key-value pairs:

- Event and View segmentation count

- Custom Crash segmentation count

- Custom APM trace metric count

- Global View and Crash segmentation count

### Breadcrumb Count

It is 100 developer-provided entries maximum by default.

SDKs limit the amount of user-set breadcrumbs that can be recorded (exceeding deletes the oldest one)

### Stack Trace Lines Per Thread

It is 30 lines maximum by default.

SDKs limit the stack trace lines that would be recorded per thread

### Stack Trace Line Length

It is 200 characters maximum by default.

SDKs limit the characters that are allowed per stack trace line (which limits the crash message length)
