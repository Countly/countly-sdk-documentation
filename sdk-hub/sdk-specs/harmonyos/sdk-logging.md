---
title: "HarmonyOS > SDK Logging"
id: 27089854037276
url: https://support.countly.com/hc/en-us/articles/27089854037276-HarmonyOS
section: "SDK Specs"
edited_at: 2026-05-20T08:48:07Z
page: ../harmonyos.md
---

## SDK Logging

The first thing you should do while integrating the SDK is enable logging. If logging is enabled, the SDK prints debug messages about its internal state and encountered problems. Messages are routed through the standard `console` API which in turn reaches `hilog`.

```typescript
import { Countly, CountlyConfig, LogLevel } from 'countly-sdk-hos';

const config = new CountlyConfig(this.context, URL, APP_KEY);
config.logging
  .enableLogging()
  .setMinLevel(LogLevel.DEBUG);

await Countly.initShared(config);
```

For production builds where writing logs to the system console is not desirable, you can attach a log listener. The listener receives each log message together with its level and can forward it to your own logging pipeline.

```typescript
config.logging.setListener((message: string, level: LogLevel) => {
  myInternalLogger.log(level, message);
});
```

### Log Line Shape

Every SDK log line follows the form `<brand> <module-tag> <message>`:

- **Brand prefix** identifies which SDK instance produced the line:

  - `[Countly]` for the shared instance created via `Countly.initShared(config)`.
  - `[Countly:<name>]` for a named instance created via `Countly.createInstance('<name>', config)`. The `<name>` is the value passed to `createInstance`; it lets you tell concurrent instances apart in a single hilog stream.
- **Module tag** identifies which internal subsystem emitted the line, e.g. `[Network]`, `[RequestQueue]`, `[ModuleEvents]`, `[ModuleSessions]`, `[ModuleViews]`, `[ModuleCrashes]`, `[ModuleConsent]`, `[ModuleConfiguration]`, `[ModuleHealthCheck]`, `[ModuleRemoteConfig]`, `[Storage]`, and the public facade traces `[Events]` / `[Views]` / `[Crashes]`.

```text
I  [Countly] [ModuleEvents] recordEvent, queued key='login' count=1 sum=0 dur=0 segmentation={...} queueSize=1
I  [Countly:analytics] [Network] REQUEST SENDING endpoint=/i usePost=true bytes=330 data=...
W  [Countly:analytics] [ModuleSessions] onEnterBackground, unbalanced lifecycle (counter went negative), clamping to 0
```

### Log Levels and Routing

The SDK exposes six logical levels. Each maps to a `console.*` call, which HarmonyOS routes through hilog with the matching severity column — so the message body does NOT carry an `[Info]` / `[Debug]` text tag (hilog already displays it).

| `LogLevel` | `console` method | hilog severity |
|---|---|---|
| `VERBOSE` | `console.debug` | D |
| `DEBUG` | `console.debug` | D |
| `INFO` | `console.info` | I |
| `WARNING` | `console.warn` | W |
| `ERROR` | `console.error` | E |
| `OFF` | (no console call) | — |

The default `minLevel` is `DEBUG`. `VERBOSE` is intended for SDK-internal triage; it intentionally floods the queue + request lifecycle.

The listener registered via `config.logging.setListener(...)` receives the fully formatted message (brand prefix included) and the numeric level, so a listener that forwards to a remote logger can preserve both the originating instance and the severity. Listener exceptions are caught and surfaced once via `console.error`, after which subsequent listener failures are suppressed to avoid recursive crashes.
