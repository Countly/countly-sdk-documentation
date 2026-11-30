---
title: "HarmonyOS > FAQ"
id: 27089854037276
url: https://support.countly.com/hc/en-us/articles/27089854037276-HarmonyOS
section: "SDK Specs"
edited_at: 2026-05-20T08:48:07Z
page: ../harmonyos.md
---

## FAQ

### Why does `initShared` return a Promise?

HarmonyOS's preferences API (`@ohos.data.preferences`) is asynchronous. The SDK needs to load the stored device ID and any queued requests before accepting new calls, which means init must be async. `await` the call before using any other SDK method.

### Will unhandled Promise rejections be captured?

Promise rejections reach the `errorManager` handler only if they bubble up to the ability scope. Where you can, `try/catch` critical async calls and use `crashes.recordHandledException` so the crash metadata matches the point where the error occurred.

### How do I reset the SDK for tests?

Call `Countly.haltAll()`. This flushes the in-memory event queue, stops all timers, and clears the static registry of instances. The next `initShared`/`createInstance` call starts fresh.

### Can I use both the shared instance and named instances at once?

Yes. The shared instance and named instances share no state; they simply coexist. Each instance has its own `applicationStateChange` subscription, so the same fg/bg event reaches all of them independently. Manual helpers like `lifecycleForegroundAll` still iterate every active instance for test-driven control.

### What happens to queued requests if the app is killed?

The request queue is persisted via `@ohos.data.preferences` after every enqueue. On next launch the SDK loads the queue and resumes sending. Requests older than the configured drop age are discarded before being sent.
