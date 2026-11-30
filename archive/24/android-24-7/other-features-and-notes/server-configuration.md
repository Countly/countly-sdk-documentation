---
title: "Android (24.7) > Other Features and Notes > Server Configuration"
id: 18156925767068
url: https://support.countly.com/hc/en-us/articles/18156925767068-Android-24-7
section: "SDK Archive"
edited_at: 2026-11-03T19:15:35Z
page: ../../android-24-7.md
---

### Server Configuration

> [!WARNING]
> This is an experimental feature!

You can make your SDK fetch some configurations you have set in your Countly server by setting `enableServerConfiguration` during init:

```java
config.enableServerConfiguration()
```
