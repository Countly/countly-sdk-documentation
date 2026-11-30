---
title: "Android (25.1) > Other Features and Notes > Server Configuration"
id: 19627885653276
url: https://support.countly.com/hc/en-us/articles/19627885653276-Android-25-1
section: "SDK Archive"
edited_at: 2026-11-03T19:15:33Z
page: ../../android-25-1.md
---

### Server Configuration

> [!WARNING]
> This is an experimental feature!

You can make your SDK fetch some configurations you have set in your Countly server by setting `enableServerConfiguration` during init:

```java
config.enableServerConfiguration()
```
