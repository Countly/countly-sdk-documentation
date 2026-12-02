---
title: "Windows > Other Features and Notes > Automatic Crash Handling Recommendations"
id: 360037754691
url: https://support.countly.com/hc/en-us/articles/360037754691-Windows
section: "SDK Specs"
edited_at: 2026-12-01T10:09:44Z
page: ../../windows.md
---

### Automatic Crash Handling Recommendations

#### .NET MAUI Applications

On .NET MAUI applications, when an uncaught exception happens, the `AppDomain.UnhandledException` event occurs. As it is a cross-platform framework, this affects each platform you target differently, and each one should be handled manually.

Subscriptions to the uncaught exception events should be placed after the SDK initialization.

To catch unhandled exceptions, subscribe to the AppDomain.UnhandledException event is needed:

```csharp
AppDomain.CurrentDomain.UnhandledException += async (sender, args) => {
  var exception = (Exception)args.ExceptionObject;
  await Countly.RecordException(exception.Message, exception.StackTrace, null, true);
};
```

It is also suggested to subscribe to TaskScheduler.UnobservedTaskException event:

```csharp
TaskScheduler.UnobservedTaskException += async (sender, args) => {
  await Countly.RecordException(args.Exception.Message, args.Exception.StackTrace, null, true);
};
```

However, some platforms need additional tweaks to handle uncaught exceptions

For Android applications:

```csharp
Android.Runtime.AndroidEnvironment.UnhandledExceptionRaiser += async (sender, args) => {
  args.Handled = true;
  await Countly.RecordException(args.Exception.Message, args.Exception.StackTrace, null, true);
};
```

For iOS/MacCatalyst applications:

This is already handled via `AppDomain.CurrentDomain.UnhandledException` but setting exception mode to UnwindNativeCode is required to catch exceptions correctly on iOS/MacCatalyst.

```csharp
ObjCRuntime.Runtime.MarshalManagedException += async (_, args) => {
  args.ExceptionMode = ObjCRuntime.MarshalManagedExceptionMode.UnwindNativeCode;
};
```

If other platforms are used rather than the above ones, please make sure you correctly handle uncaught exceptions for them.

You can check a sample implementation from our Windows SDK [GitHub](https://github.com/Countly/countly-sdk-windows/tree/master/netstd/MauiSampleApp) page.
