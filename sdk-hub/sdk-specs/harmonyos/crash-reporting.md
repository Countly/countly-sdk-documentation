---
title: "HarmonyOS > Crash Reporting"
id: 27089854037276
url: https://support.countly.com/hc/en-us/articles/27089854037276-HarmonyOS
section: "SDK Specs"
edited_at: 2026-05-20T08:48:07Z
page: ../harmonyos.md
---

## Crash Reporting

The SDK can automatically capture uncaught exceptions via `@ohos.app.ability.errorManager`. It can also record handled exceptions that the developer explicitly reports.

### Setup

```typescript
const config = new CountlyConfig(this.context, URL, APP_KEY);
config.crashes
  .enableCrashReporting()
  .setCustomCrashSegmentation({ 'build': 'debug' })
  .setGlobalCrashFilterCallback((crash) => {
    // Redact before sending; return true to drop the report.
    crash.stackTrace = crash.stackTrace.replace(/token=[^\s]+/g, 'token=REDACTED');
    return false;
  })
  .enableRecordAllThreadsWithCrash();

await Countly.initShared(config);
```

### Reporting Handled and Unhandled Exceptions

```typescript
try {
  doRiskyWork();
} catch (err) {
  await Countly.sharedInstance().crashes.recordHandledException(err as Error, {
    'area': 'checkout'
  });
}

// For explicit fatal cases:
await Countly.sharedInstance().crashes.recordUnhandledException(err as Error, null);
```

### Worker Thread Stacks

When `enableRecordAllThreadsWithCrash()` is set, the SDK includes the main thread stack by default. To enrich reports with stacks from your TaskPool / Worker threads, register a provider that returns the latest known stack for each worker (typically maintained over `postMessage`):

```typescript
Countly.sharedInstance().crashes.setThreadStackProvider(() => [
  { name: 'worker-1', stack: latestStackFromWorker1 },
  { name: 'worker-2', stack: latestStackFromWorker2 }
]);
```

### Breadcrumbs

Breadcrumbs are short free-form log lines you add as you navigate the app. When a crash is recorded, the most recent breadcrumbs are included as the `_logs` field so you can see the path that led to the crash.

```typescript
Countly.sharedInstance().crashes.addCrashBreadcrumb('entered-checkout');
Countly.sharedInstance().crashes.addCrashBreadcrumb('tapped-pay');
```
