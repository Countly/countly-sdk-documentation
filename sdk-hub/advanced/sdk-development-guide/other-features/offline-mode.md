---
title: "SDK Development Guide > Other Features > Offline Mode"
id: 360037753291
url: https://support.countly.com/hc/en-us/articles/360037753291-SDK-Development-Guide
section: "Advanced"
edited_at: 2026-11-30T13:40:31Z
page: ../../sdk-development-guide.md
---

### Offline Mode

Offline mode is described under Device ID Management, in [Offline Mode](../../sdk-development-guide.md#offline-mode). The SDK records under a placeholder device ID and sends nothing until it leaves offline mode. It enters offline mode with `enableOfflineMode()`, and leaves it with `disableOfflineMode()`, `setID()` or one of the device ID change methods.
