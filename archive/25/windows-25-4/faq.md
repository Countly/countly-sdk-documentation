---
title: "Windows (25.4) > FAQ"
id: 29588415869340
url: https://support.countly.com/hc/en-us/articles/29588415869340-Windows-25-4
section: "SDK Archive"
edited_at: 2026-08-14T06:14:48Z
page: ../windows-25-4.md
---

## FAQ

### What Information Is Collected by the SDK?

The following description mentions data that is collected by SDK to perform their functions and implement the required features. Before any of it is sent to the server, it is stored locally. For further information please have a look [here](https://support.count.ly/hc/en-us/articles/9290669873305-A-deeper-look-at-SDK-concepts#h_01HJ5MD0WB97PA9Z04NG2G0AKC).

### Is Windows SDK Compatible With .Net Maui

.NET Multi-platform App UI (.NET MAUI) is a cross-platform framework for creating native mobile and desktop apps with C# and XAML. It is compatible with all .NET Standard 2.0 libraries.

One of our Windows SDK targets .NET Standard 2.0 so you should be able to use our Windows SDK in your .Net Maui applications without any hurdles.

A sample .NET MAUI application with the SDK integration is available on the Windows SDK [GitHub](https://github.com/Countly/countly-sdk-windows/blob/staging/netstd/MauiSampleApp/MauiExceptions.cs) page. It showcases the basic Windows SDK functionalities and a sample automatic crash handling logic.

### The request was aborted: Could not create SSL/TLS secure channel

For .NET Framework 4.5 and older versions, the default protocols are SSL 3.0 and TLS 1.0.
When working with those .NET versions, WebRequests are created with default protocols. However, because TLS 1.1 is not supported and TLS 1.2 is forced to be used, the protocol should be overridden:

```csharp
ServicePointManager.SecurityProtocol = (SecurityProtocolType)3072;
```

Before initialization of the Countly Windows SDK, this should be overridden like above.

[Here](https://stackoverflow.com/questions/2859790/the-request-was-aborted-could-not-create-ssl-tls-secure-channel) are the detailed explanations and further discussions about the issue.
