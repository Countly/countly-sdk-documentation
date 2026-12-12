---
title: "Android > SDK Footprint and Performance"
id: 360037754031
url: https://support.countly.com/hc/en-us/articles/360037754031-Android
section: "SDK Specs"
edited_at: 2026-12-04T09:19:53Z
page: ../android.md
---

## SDK Footprint and Performance

The SDK is a guest in your app, so we measure what it costs your app on every change we make to it. This section lists what it adds to an app and how we keep those numbers small.

### What the SDK Adds to Your App

We build a minimal app twice: once with the SDK started in `Application.onCreate`, with automatic sessions, view tracking, and crash reporting, and once without the SDK at all. The difference between the two is what the SDK costs an app.

| What | Cost | How it is measured |
|---|---|---|
| App size | About 97 kB | Release build with R8 shrinking, the APK with the SDK compared with the APK without it |
| Memory | About 0.6 MB of heap | Heap size right after the first cold start, on an emulator (API level 33) |
| Main thread at init | About 4 ms | Time `init` takes on the main thread during a cold start, on an emulator (API level 33) |
| Cold start time | No measurable difference | Time to the first frame, cold starts interleaved with the app without the SDK, on an emulator (API level 33) |
| Native crash reporting | About 0.9 MB to 1.4 MB per ABI | Only if you add the optional `sdk-native` module; Google Play delivers one ABI to each device |

Emulator numbers show the difference the SDK makes, not the exact numbers of a given phone. The size numbers are exact and do not depend on the device.

### How We Keep It Small

Every change to the SDK goes through these checks:

- **Size:** before the change is merged, the size of the library and of its native libraries is compared with the previous version, and a change that grows it by more than 2% needs an explicit approval.
- **Work:** for fixed scenarios (a session, views, a crash, consent changes, and device ID changes), the number of storage writes, the bytes written, and the requests and bytes queued must stay exactly the same unless the change is deliberate.
- **Call cost:** the time and memory that `init`, `recordEvent`, view tracking, saving a user profile, adding a request to a full queue, sending the stored requests, and one tick of the SDK timer take are compared with the previous version on the same device.
- **Leaks:** the whole test suite runs with a leak detector, and any Activity or View the SDK keeps after it is gone fails the check.
- **App impact:** after the change is merged, cold starts, cold starts with a full request queue after a long time offline, memory, and frame times while moving between screens are measured with and without the SDK.

The SDK also keeps its own work off your app's way: it sends requests from a background thread, batches events into requests, can compress requests when you enable `enableRequestCompression` and your server supports it, and wakes up once a minute by default to send what is queued.

### Measuring the SDK in Your App

To see what the SDK costs in your own app, you can wrap its initialization in a trace section and look at it with the Android Studio profiler or a Macrobenchmark test:

```java
Trace.beginSection("Countly.init");
try {
    Countly.sharedInstance().init(config);
} finally {
    Trace.endSection();
}
```

To compare startup and memory with and without the SDK, build your app once without the SDK and measure both builds the same way, on the same device.
