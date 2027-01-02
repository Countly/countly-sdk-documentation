---
title: "Windows > Adding the SDK to the Project"
id: 360037754691
url: https://support.countly.com/hc/en-us/articles/360037754691-Windows
section: "SDK Specs"
edited_at: 2026-12-28T09:27:00Z
page: ../windows.md
---

## Adding the SDK to the Project

To install the package, you can use either the NuGet Package Manager or the Package Manager Console. When you install a package, NuGet records the dependency, either in your project file or a `packages.config` file (depending on the project format).

1. In Solution Explorer, right-click **References/Dependencies** and choose **Manage NuGet Packages**.
   ![](https://support.countly.com/hc/article_attachments/29589180729244)
2. Choose "nuget.org" as the **Package source**, select the **Browse** tab, search for **Countly**, select that package in the list, and select **Install**:

   ![The NuGet Package Manager with Countly entered in the search box, the Countly package selected, and the Install button highlighted](https://support.countly.com/hc/article_attachments/32878715284252)
3. Accept any license prompts.

Or install it from the Package Manager Console (**use the latest SDK version currently available, not specifically the one shown in the sample below**):

```bash
Install-Package Countly -Version 26.12.0
```

### Adding the UI Package

The optional `Countly.UI.WebView2` package is only needed if you want the SDK to display feedback widgets (WPF and WinForms) or content (WPF) on screen. It targets .NET Framework 4.6.2 and .NET 8.0 (Windows), and it depends on the core `Countly` package and `Microsoft.Web.WebView2`.

You can install it the same way from nuget.org by searching for **Countly.UI.WebView2**, or from the Package Manager Console:

```bash
Install-Package Countly.UI.WebView2 -Version 26.1.0
```

The UI package has its own version numbers and is released separately from the core package. Version 26.1.0 depends on `Countly` 26.1.0 or newer, so it works with the latest core package. If your project also references `Countly` directly, reference the latest version.

> [!NOTE]
> From version 26.12.0, the assembly version of `Countly.dll` stays 26.1.0.0 in every release, so on .NET Framework the UI package and other libraries built against SDK 26.1.0 or later work with every later SDK version without binding redirects. The file version and the package version show the release.

At runtime the package requires the Microsoft Edge WebView2 Evergreen Runtime on the machine. It is preinstalled on Windows 11 and on most updated Windows 10 devices. You can check its availability with:

```csharp
bool available = WebView2Runtime.IsAvailable(out string version);
```

If the runtime is missing, presentation calls log the problem and return without showing anything: they never throw.
