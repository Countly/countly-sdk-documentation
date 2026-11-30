---
title: "Android > Managing Multiple Instances"
id: 360037754031
url: https://support.countly.com/hc/en-us/articles/360037754031-Android
section: "SDK Specs"
edited_at: 2026-11-30T13:15:31Z
page: ../android.md
---

## Managing Multiple Instances

An app can report to more than one Countly app at the same time, for example to your own app and to a partner's. Next to the default instance from `Countly.sharedInstance()`, you can create named instances. Each named instance has its own config, storage, request and event queues, device ID, session, and consent state.

```java
CountlyConfig partnerConfig = new CountlyConfig(this, PARTNER_APP_KEY, PARTNER_SERVER_URL);
Countly partner = Countly.instance("partner");
partner.init(partnerConfig);

// each instance records on its own
Countly.sharedInstance().events().recordEvent("event_a");
partner.events().recordEvent("event_b");
```

The name is the only identity of an instance: calling `Countly.instance(name)` again with the same name returns the same instance. Any stable string works as a name. A `null` or empty name returns the default instance.

> [!WARNING]
> A named instance starts with empty storage. It does not reuse the device ID of the default instance, so unless its config gives one, it generates a device ID and the Countly Server sees a new user. It also does not send what the default instance has queued. Do not move an existing integration from `Countly.sharedInstance()` onto a named instance. Keep the default instance as your primary one and add named instances next to it.

### Accessing Instances

`Countly.instance(name)` creates the instance when it does not exist yet. To get an instance without creating one, use `Countly.getInstance(name)`, which returns `null` for an unknown name. `Countly.listInstances()` returns the names of the instances that have been created so far, whether or not they are initialized.

```java
Countly partner = Countly.getInstance("partner");
if (partner != null && partner.isInitialized()) {
  partner.events().recordEvent("purchase");
}

List<String> instanceNames = Countly.listInstances();
```

### Removing an Instance

When you no longer need a named instance, remove it:

```java
Countly.removeInstance("partner");
```

Removing stops the instance and frees it, but keeps its stored data. Its queued requests and events, device ID, consent state, and cached remote config values stay on the device. To use the name again, get a new instance with `Countly.instance(name)` and initialize it, and it continues from the stored data. A reference that you kept from before the removal no longer works: its `init` call is ignored. The default instance cannot be removed.

### Limitations

- Push notifications and native crash reporting stay with the default instance. Set them up on `Countly.sharedInstance()`.
- One content or feedback widget is shown at a time across all instances.
- A named instance records unhandled crashes only when its own config enables crash reporting.
- Each initialized instance has its own threads, timers, and storage files. Use a few fixed names instead of creating instances from unbounded dynamic names.
- Give each instance its own `CountlyConfig` object. Sharing one config object works, but a change made to it later can also affect the other instances.
