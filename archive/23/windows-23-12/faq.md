---
title: "Windows (23.12) > FAQ"
id: 27983325097241
url: https://support.countly.com/hc/en-us/articles/27983325097241-Windows-23-12
section: "SDK Archive"
edited_at: 2024-01-24T08:12:45Z
page: ../windows-23-12.md
---

## FAQ

### What Information Is Collected by the SDK

The following description mentions data that is collected by SDK to perform their functions and implement the required features. Before any of it is sent to the server, it is stored locally.

*When sending any network requests to the server, the following things are sent in addition to the main data:
- Timestamp of when the request is created
- Current hour
- Current day of week
- Current timezone
- SDK version
- SDK name

* If sessions are used then it would record the session start time, end time, and duration

* If sessions are used then also device metrics are collected which contains:
- Screen resolution
- Screen density
- OS name
- OS version
- App version
- Locale identifier

* When events are recorded, the following information collected:
- Time of event
- Current hour
- Current day of week

* If crash tracking is enabled, it will collect the following information at the time of the crash:
- OS name
- OS version
- Device resolution
- App version
- Time of the crash
- Crash stack trace
- Error description
- Total RAM
- If there is a network connection

Any other information like data in events, location, user profile information, or other manual requests depends on what the developer decides to provide and is not collected by the SDK itself.

### Is Windows SDK Compatible With .Net Maui

.NET Multi-platform App UI (.NET MAUI) is a cross-platform framework for creating native mobile and desktop apps with C# and XAML. It is compatible with .NET 6 runtime (or rather .NET Core 5). All .NET Core versions (2.0 and above) are compatible with .NET Standard 2.0 libraries.

As one of our Windows SDK flavors targets '.NET Standard' you should be able to use our Windows SDK in your .Net Maui applications without any hurdle.

However there a couple of issues to touch upon. On .NET MAUI applications, when an uncaught exception happens the `AppDomain.UnhandledException` event occurs. As it is a cross-platform framework this effects the each platform you target differently and each one should need. For Android applications all exceptions should go through the `Android.Runtime.AndroidEnvironment.UnhandledExceptionRaiser` event instead of the `AppDomain.CurrentDomain.UnhandledException` event. And for iOS and Mac Catalyst, handling of the `UnwindNativeCode` value is necessary.

So for reporting native crashes using [this](https://gist.github.com/mattjohnsonpint/7b385b7a2da7059c4a16562bc5ddb3b7) class in your project would provide a handler that would work on major platforms with the mentioned logic. To handle uncaught exceptions correctly we catch iOS and Android errors at lines [29](https://gist.github.com/mattjohnsonpint/7b385b7a2da7059c4a16562bc5ddb3b7#file-mauiexceptions-cs-L29) and [40](https://gist.github.com/mattjohnsonpint/7b385b7a2da7059c4a16562bc5ddb3b7#file-mauiexceptions-cs-L40) respectively. After catching them, we route all unhandled exceptions from different platforms through [this](https://gist.github.com/mattjohnsonpint/7b385b7a2da7059c4a16562bc5ddb3b7#file-mauiexceptions-cs-L8) event handler.

Usage:

```
MauiExceptions.UnhandledException += (sender, args) =>
 {
   Countly.RecordException(args.ExceptionObject.ToString(), null, null, true).Wait();
 };
```

Windows SDK [GitHub](https://github.com/Countly/countly-sdk-windows/) page contains a sample project to test the basic functionality.
