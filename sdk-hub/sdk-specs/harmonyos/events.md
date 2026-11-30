---
title: "HarmonyOS > Events"
id: 27089854037276
url: https://support.countly.com/hc/en-us/articles/27089854037276-HarmonyOS
section: "SDK Specs"
edited_at: 2026-05-20T08:48:07Z
page: ../harmonyos.md
---

## Events

Events capture actions or interactions. The SDK batches them until the event queue threshold is reached, then combines them into a single request.

### Recording Events

```typescript
const events = Countly.sharedInstance().events;

// simplest form
await events.recordEvent('login');

// with segmentation
await events.recordEvent('level_completed', {
  level: 2,
  score: 500
});

// with count, sum, duration
await events.recordEvent('purchase', { screen: 'main' }, 1, 2.99, 30);

// record an event that happened in the past, pass a Unix epoch in ms
await events.recordPastEvent('signup', { source: 'import' }, 1, 0, 0,
  Date.now() - 60_000);
```

### Timed Events

Start a timer, do work, then end it: the SDK calculates the duration and records it automatically.

```typescript
const events = Countly.sharedInstance().events;
events.startEvent('checkout');
// ... user flows through checkout ...
await events.endEvent('checkout', { status: 'completed' }, 1, 0);

// or discard:
events.cancelEvent('checkout');
```
