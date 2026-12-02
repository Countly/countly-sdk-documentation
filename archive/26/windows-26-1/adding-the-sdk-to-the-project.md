---
title: "Windows (26.1) > Adding the SDK to the Project"
id: 32244401711516
url: https://support.countly.com/hc/en-us/articles/32244401711516-Windows-26-1
section: "SDK Archive"
edited_at: 2026-12-01T10:09:41Z
page: ../windows-26-1.md
---

## Adding the SDK to the Project

To install the package, you can use either the NuGet Package Manager or the Package Manager Console. When you install a package, NuGet records the dependency, either in your project file or a `packages.config` file (depending on the project format).

1. In Solution Explorer, right-click **References/Dependencies** and choose **Manage NuGet Packages**.
   ![](https://support.countly.com/hc/article_attachments/32244365059868)
2. Choose "nuget.org" as the **Package source**, select the **Browse** tab, search for **Countly**, select that package in the list, and select **Install**:![](https://support.countly.com/hc/article_attachments/32244401707804)
3. Accept any license prompts.

### Adding the UI Package

The optional `Countly.UI.WebView2` package is only needed if you want the SDK to display feedback widgets (WPF and WinForms) or content (WPF) on screen. It targets .NET Framework 4.6.2 and .NET 8.0 (Windows), and it depends on the core `Countly` package and `Microsoft.Web.WebView2`.

You can install it the same way from nuget.org by searching for **Countly.UI.WebView2**, or from the Package Manager Console:

```bash
Install-Package Countly.UI.WebView2
```

At runtime the package requires the Microsoft Edge WebView2 Evergreen Runtime on the machine. It is preinstalled on Windows 11 and on most updated Windows 10 devices. You can check its availability with:

```csharp
bool available = WebView2Runtime.IsAvailable(out string version);
```

If the runtime is missing, presentation calls log the problem and return without showing anything: they never throw.
