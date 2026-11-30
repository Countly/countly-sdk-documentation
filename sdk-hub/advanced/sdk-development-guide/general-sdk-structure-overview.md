---
title: "SDK Development Guide > General SDK Structure Overview"
id: 360037753291
url: https://support.countly.com/hc/en-us/articles/360037753291-SDK-Development-Guide
section: "Advanced"
edited_at: 2026-11-30T13:40:31Z
page: ../sdk-development-guide.md
---

## General SDK Structure Overview

Depending on the SDK's environment and language, a different set of features can be supported. Some features work on any platform, whereas others are platform-specific. For example, a desktop app may not provide telecom operator information.

Note that function and argument names in this guide are only examples. Follow your platform's, environment's and language's best practices when creating and naming functions and variables.

Core features are the minimal set of features that every SDK must support. These features are platform-independent:

- [Device ID management](../sdk-development-guide.md#device-id-management), including offline mode
- [Sessions](../sdk-development-guide.md#sessions) (automatic and manual)
- [Events](../sdk-development-guide.md#events), including timed events
- [Views](../sdk-development-guide.md#view-tracking)
- [Crash reporting](../sdk-development-guide.md#crash-reporting)
- [User profiles](../sdk-development-guide.md#user-profiles)
- [User consent](../sdk-development-guide.md#user-consent)
- [Location](../sdk-development-guide.md#recording-location)
- [Remote config and A/B testing](../sdk-development-guide.md#remote-config)
- [SDK Behavior Settings](../sdk-development-guide.md#sdk-behavior-settings)
- [Health checks](../sdk-development-guide.md#health-checks)
- [Backoff mechanism](../sdk-development-guide.md#backoff-mechanism)
- [Parameter tampering protection](../sdk-development-guide.md#parameter-tampering)
- [SDK internal limits](../sdk-development-guide.md#sdk-internal-limits)
- [Logging](../sdk-development-guide.md#logging--debug-mode)

The following features are required where the platform allows them:

- [Push notifications](../sdk-development-guide.md#push-notifications)
- [Feedback widgets](../sdk-development-guide.md#user-feedback) (NPS, surveys, rating)
- [Content zone](../sdk-development-guide.md#content-zone)
- [Heatmaps and scroll tracking](../sdk-development-guide.md#heatmaps) (web)
- [Attribution](../sdk-development-guide.md#attribution)
- [Backend mode](../sdk-development-guide.md#backend-mode) (server SDKs)

[Application Performance Monitoring (APM)](../sdk-development-guide.md#application-performance-monitoring) is dropped: it is not required, and new SDKs don't implement it.

### Initialization

The SDK provides a shared (default) instance, for example `Countly.sharedInstance()`, which is enough for most apps. Before the SDK can work, the developer initializes it once with a config object that holds at least the server URL and the app key, and optionally a device ID; if no device ID is given, the SDK generates one. See Initialization and Init Configuration under Integration.

```text
CountlyConfig config = new CountlyConfig("https://your.server.ly", "YOUR_APP_KEY");
config.setDeviceId("user-123"); // optional
Countly.sharedInstance().init(config);
```

- **Init is called once.** A second call is ignored with a warning log and does not change the settings.
- **Calls made before init.** In a browser, the SDK script usually loads asynchronously, so page code may call the SDK before it is initialized. A browser SDK therefore keeps the calls made before init in a queue (for example a `Countly.q` array) and runs them in order after init. Other SDKs ignore a call made before init, with a warning log.
- **No crash because of a missing init.** A public method must never throw because the SDK is not initialized. A method that returns a feature interface (for example `events()`) never returns null: it returns an object whose calls are ignored with a warning, so that chained calls such as `Countly.sharedInstance().events().recordEvent("purchase")` do not crash the app.

### Multi-Instance Support

An SDK may support running several independent instances at the same time, for example when an app reports to its own Countly app and to a partner's Countly app. This is optional. If an SDK supports it, these rules apply:

- Each additional instance has a developer-given name, and that name is its only identity. The config plays no part in it, so two instances may use the same app key or the same server. The shared instance has no name and is always available.
- Each instance has its own config, device ID, session state, consent state, request and event queues, and persistent storage, separated by the instance name. Instances must not share state or interfere with each other.
- Creating an instance with a name that is already in use returns the existing instance, with a warning log; it does not replace it.
- Lifecycle callbacks (foreground and background) are forwarded to all active instances.
- Each instance can be initialized, [halted](../sdk-development-guide.md#halt-testing-only) and destroyed independently. Halting or destroying one instance does not affect the others or the shared instance.

A typical multi-instance pattern:

```text
CountlyConfig partnerConfig = new CountlyConfig(partnerServerUrl, partnerAppKey);
Countly partner = Countly.instance("partner");
partner.init(partnerConfig);

// Each instance tracks independently
Countly.sharedInstance().events().recordEvent("event_a");
partner.events().recordEvent("event_b");
```

### Modular Architecture

The SDK should be structured as a collection of independent modules, each responsible for a single feature (sessions, events, views, crashes, etc.). Modules should communicate through a well-defined internal interface rather than directly referencing each other.

Each module should:

- Have a clear lifecycle, with hooks for: init finished, halt, app going to the foreground and the background, consent change, device ID change (with and without merge), and SDK Behavior Settings change
- Keep its state per SDK instance, with no static or global state, so that multiple instances work
- Be independently testable
- Only activate when its required consent is granted
- React to cross-cutting events (device ID change, consent change, SDK Behavior Settings change) through a shared notification mechanism

### Thread Safety

All public API methods must be thread-safe. The SDK should handle being called from any thread without causing race conditions or crashes. Internal state (queues, maps, counters) should be protected using the platform's appropriate concurrency primitives (synchronized blocks, locks, serial queues, etc.).

- Public methods return quickly. Network operations and disk I/O are performed off the main/UI thread.
- Callbacks to the developer are delivered on the main/UI thread where the platform convention expects it, and the documentation states which thread a callback runs on.
- The SDK does not hold its internal locks while it calls developer code (callbacks and listeners), so that a callback that calls back into the SDK cannot cause a deadlock.
- An unexpected error inside the SDK must not crash the app: public methods catch it and log it.

### Testing Requirements

Code coverage is measured in CI on every pull request and reported with it. A pull request that lowers the coverage fails. Every new feature and every bug fix comes with tests that cover it; a bug fix comes with a test that fails without the fix.

Test suites should cover:

- **Unit tests** for each module in isolation (mocked dependencies)
- **Integration tests** for cross-module interactions (e.g., consent change affecting sessions and views)
- **Request validation tests** verifying the correct parameters are sent for each feature
- **Edge case tests** for invalid inputs, out-of-order calls, and boundary conditions
- **Concurrency tests** to verify thread safety of public APIs
- **Storage tests** to verify persistence and recovery across SDK restarts

Tests are automated and run in CI on every pull request. Coverage reports are kept, so that coverage can be tracked over time.

### Closing the SDK

An SDK that can keep the app, the process or the device from closing while it sends requests offers two ways to close, because only the app knows whether it can wait. For example, an SDK that runs on a server or a desktop is often stopped on the main thread while the app closes, and waiting there for the network holds up the device. The app chooses the way in the init config.

```text
CountlyInstance.stop()
CountlyConfig.enableImmediateRequestOnStop()
```

**Logic:** Closes the SDK.

- Both ways first move the pending events into a request and end the session the SDK tracks automatically, so that everything recorded is queued
- Close by sending, the default: before its threads stop, the SDK sends the queued requests once more. This send doesn't wait for a backoff pause and starts none (see Backoff Mechanism). A request that failed shortly before still waits for its cool-down, because the server is likely unreachable and trying again would only delay closing. Each request is bound by the request timeout
- Close directly, with enableImmediateRequestOnStop(): the SDK stops at once and sends nothing more. With persistent storage nothing is lost, because the queue is sent at the next start. In a memory mode the requests that were not sent are lost; choosing this is the developer's decision

### Halt (Testing Only)

Tests often need a clean SDK: one test ends, and the next one initializes the SDK again with another config. For this, the SDK offers a halt call that returns an instance to the state it had before init. It exists for tests only. It throws away data that was not sent yet, so a released app must never call it.

```text
CountlyInstance.halt()
```

**Logic:** Returns the instance to the state before init.

- Logs a warning that the call is meant for testing
- Sends nothing: no end_session, no view end events, no pending events or user profile changes. Whatever was not sent is lost
- Stops every timer and running task of the SDK: the update timer, the behavior settings timer, the content zone timer, a backoff pause, a running connection test (its report is dropped) and log gathering (paused until the next start, see Log Gathering)
- A request that is already on its way finishes, but its answer is ignored
- Deletes everything the instance has stored: the request and event queues, the device ID and its type, the stored behavior settings, remote config values, health check counters, push and star rating state, and anything else the features keep
- Clears the in-memory state: consent, timed events, running views, location values, global segmentations, registered callbacks
- Calls made after halt are handled like calls before init (see Initialization)
- In an SDK with several instances, it halts only the instance it is called on, and deletes only that instance's storage
