---
title: "C++ > Multiple SDK Instances"
id: 4416163384857
url: https://support.countly.com/hc/en-us/articles/4416163384857-C
section: "SDK Specs"
edited_at: 2026-11-30T13:15:46Z
page: ../cpp.md
---

## Multiple SDK Instances

Several `Countly` instances can run in the same process, each with its own app key, server URL, queues, storage, and update thread. `getInstance()` without a name returns the default instance, and `getInstance("")` is the same as `getInstance()`.

```cpp
cly::Countly& main = cly::Countly::getInstance();
cly::Countly& second = cly::Countly::createInstance("second");
second.setDeviceID("device-id-2");
second.setDatabasePath("second_instance.db"); // each instance that stores data in SQLite needs its own path
second.start("SECOND_APP_KEY", "https://try.count.ly", 443, true);
```

The following static methods manage named instances:

- **getInstance(name)** - returns the instance with the given name, creating it if it does not exist.
- **createInstance(name)** - creates a named instance and returns it.
- **findInstance(name)** - returns a pointer to the named instance or `nullptr`; never creates one.
- **hasInstance(name)** - returns whether an instance with that name exists.
- **destroyInstance(name)** / **destroyAllInstances()** - destroy instances and release their resources.
- **shutdownNetworking()** - for hosts that load and unload the SDK without exiting the process: shuts down process-wide networking after all instances have been destroyed.

> [!WARNING]
> When the SDK is built with SQLite, every instance that stores its data in SQLite must use its own database path. A second instance claiming a path that is already in use logs an error and does not initialize. An instance without a path keeps its data in memory.
