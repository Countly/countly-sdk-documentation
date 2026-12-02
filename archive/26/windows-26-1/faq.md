---
title: "Windows (26.1) > FAQ"
id: 32244401711516
url: https://support.countly.com/hc/en-us/articles/32244401711516-Windows-26-1
section: "SDK Archive"
edited_at: 2026-12-01T10:09:41Z
page: ../windows-26-1.md
---

## FAQ

### What Information Is Collected by the SDK?

The following description mentions data that is collected by SDK to perform their functions and implement the required features. Before any of it is sent to the server, it is stored locally. For further information please have a look [here](https://support.countly.com/hc/en-us/articles/9290669873305-A-deeper-look-at-SDK-concepts#h_01HJ5MD0WB97PA9Z04NG2G0AKC).

### Is the Windows SDK Compatible With .NET MAUI?

.NET Multi-platform App UI (.NET MAUI) is a cross-platform framework for creating native mobile and desktop apps with C# and XAML. It is compatible with all .NET Standard 2.0 libraries.

One of our Windows SDK targets .NET Standard 2.0 so you should be able to use our Windows SDK in your .NET MAUI applications without any hurdles.

A sample .NET MAUI application with the SDK integration is available on the Windows SDK [GitHub](https://github.com/Countly/countly-sdk-windows/blob/staging/netstd/MauiSampleApp/MauiExceptions.cs) page. It showcases the basic Windows SDK functionalities and a sample automatic crash handling logic.

### Why Do I Not See Feedback Widgets or Content on Screen?

If the presentation calls return without showing anything, check the following, in order:

- The `Countly.UI.WebView2` package is installed, and the WebView2 Evergreen Runtime is available on the machine. You can verify it with `WebView2Runtime.IsAvailable`.
- If consent is required, `Feedback` or `Content` consent has been given. Without it, the corresponding interface performs no actions.
- The presentation call is made on the UI thread, after the SDK has been initialized.
- For content: content display is currently supported on WPF only, and the server must have content targeted at the current user.
- For feedback widgets: the server must have widgets that target your application.

### The request was aborted: Could not create SSL/TLS secure channel

For .NET Framework 4.5 and older versions, the default protocols are SSL 3.0 and TLS 1.0.
When working with those .NET versions, WebRequests are created with default protocols. However, because TLS 1.1 is not supported and TLS 1.2 is forced to be used, the protocol should be overridden:

```csharp
ServicePointManager.SecurityProtocol = SecurityProtocolType.Tls12;
```

Before initialization of the Countly Windows SDK, this should be overridden like above.

[Here](https://stackoverflow.com/questions/2859790/the-request-was-aborted-could-not-create-ssl-tls-secure-channel) are the detailed explanations and further discussions about the issue.
