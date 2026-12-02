---
title: "Windows > SDK Behavior Settings"
id: 360037754691
url: https://support.countly.com/hc/en-us/articles/360037754691-Windows
section: "SDK Specs"
edited_at: 2026-12-01T10:09:44Z
page: ../windows.md
---

## SDK Behavior Settings

The SDK fetches its behavior settings from your Countly server during initialization, stores them locally, and applies them on top of your local configuration. This mechanism is enabled by default, and it allows the server to adjust how deployed apps behave without an app update: it can gate tracking and networking, gate individual features (sessions, views, custom events, crash reporting, location, and content), adjust queue sizes, intervals, and internal limits, filter recorded events, segmentation keys, and user properties, define journey trigger events and views, send [content triggers](../windows.md#content-triggers), and drop queued requests older than a configured age.

The Enter Content Zone setting applies only when the SDK starts: the SDK uses the settings it has at that moment, or the first answer of the server when it has none yet. A later change applies at the next start.

### Providing Settings

You can seed the SDK with a settings JSON of your own, e.g., for the very first run or for offline scenarios. Provided settings act as a fallback: settings fetched and stored from the server take precedence over them.

```csharp
//a full {v,t,c} envelope or a bare config object as JSON
cc.SetSDKBehaviorSettings(sdkBehaviorSettingsJson);
```

### Disabling Updates

If you do not want the SDK to fetch behavior settings from the server, you can disable only the network fetch. Provided and previously stored settings still load and apply.

```csharp
cc.DisableSDKBehaviorSettingsUpdates();
```

Content triggers and request compression also depend on the SDK behavior settings answer, so they do not work while the updates are disabled.
