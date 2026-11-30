---
title: "SDK Development Guide > Device Metrics"
id: 360037753291
url: https://support.countly.com/hc/en-us/articles/360037753291-SDK-Development-Guide
section: "Advanced"
edited_at: 2026-11-30T13:40:31Z
page: ../sdk-development-guide.md
---

## Device Metrics

### Exposed Methods

**Config Methods**

```text
CountlyConfig.setMetricOverride(metricOverride: Map<String, String>)
```

**Instance Methods**

```text
CountlyInstance.recordMetrics(metricOverride: Map<String, String>)
```

### Implementation Details

For config method **setMetricOverride**

```text
CountlyConfig.setMetricOverride(metricOverride: Map<String, String>)
```

**Valid values**

- A null or empty map is ignored with a warning.
- Null or empty keys and values are skipped with a warning.

**Logic:** Every time the SDK builds metrics, it first collects the device's own values and then applies these overrides: an override replaces the collected value with the same key.

- An override of "_app_version" also changes the "av" parameter of every request.
- The server keeps only the metric keys listed in General Information, so an override with any other key is not stored.
- The overrides are kept in memory for the life of the SDK instance.

For instance method **recordMetrics**

```text
CountlyInstance.recordMetrics(metricOverride: Map<String, String>)
```

**Valid values:** metricOverride is nullable; null or empty keys and values are skipped with a warning

**Logic:** Sends the device metrics without starting a session, so that the user's profile and the metric reports are updated.

1. The SDK collects the device metrics.
2. It applies the overrides from the config, then the overrides given to this call.
3. It queues a request with the base request parameters and a "metrics" parameter holding the result.

### General Information

Metrics describe the device and the app: the operating system, the device model, the app version, the screen, the language, and so on. The server shows them in its technology reports (platforms, devices, app versions, resolutions, densities, carriers, languages, sources, browsers) and keeps the latest values in the user's profile.

Metrics are sent:

- with `begin_session=1`, on every session start;
- with remote config fetch requests, so that the server can choose values by device;
- with the health check, which carries only `_app_version`;
- with `recordMetrics`.

Metrics added to a request need the "metrics" consent, in addition to the consent of the feature that sends the request (see Consent below).

A browser SDK also adds `metrics` with only `_ua` to every request. The server derives the operating system, the browser and the device from it.

The SDK collects metrics fresh every time it builds them; it does not keep the values from init, so that changes such as a new locale are picked up. It should collect as many metrics as the platform allows, and the developer can override them (`setMetricOverride`). Possible metrics are listed in the documents below:

- [API Reference](https://api.count.ly/api/core/bulk/ingestion)
- [Metrics Collected By Us](https://support.countly.com/hc/en-us/articles/9290669873305#h_01HJ5PA5GMQSE8ATC3FJ6VAGP3)

**Complete Device Metrics List:** The server keeps only these keys; any other key in "metrics" is ignored.

```text
_os              - operating system name, one of the names listed below
_os_version      - OS version only, without the OS name (e.g., "14", "17.4")
_device          - device model name (e.g., "Pixel 8", "iPhone15,2")
_device_type     - device form factor: "mobile", "tablet", "desktop", "smarttv", "wearable"
_manufacturer    - device manufacturer (e.g., "Samsung"), where available
_resolution      - screen resolution in pixels, "WIDTHxHEIGHT" (e.g., "1080x2340")
_density         - screen density in the platform's own format (e.g., "XHDPI" on
                   Android, "@2x" on Apple platforms, the devicePixelRatio such as
                   1.25 in browsers)
_locale          - device language and region (e.g., "en_US"; the server also accepts "en-US")
_app_version     - application version (the same value as the "av" parameter)
_carrier         - mobile carrier name; left out when the platform cannot provide it
                   (for example "--" on iOS 16.4 and later)
_store           - the store or source the app was installed from, where available
_has_hinge       - whether the device is foldable, where available
_browser         - browser name (browser SDKs)
_browser_version - browser version (browser SDKs)
_ua              - user agent string (browser SDKs)
```

All SDKs must identify the same platform with the same string, so the **_os** metric must be one of these names. The server matches them without regard to case and uses them to keep each platform's OS versions apart; an unknown name mixes the OS versions of different platforms in the reports. The version goes into **_os_version**, not into the name ("Windows" and "10", not "Windows 10").

- **Android** - for Android
- **iOS** - for iOS and iPadOS
- **macOS** - for macOS
- **tvOS** - for Apple TV
- **watchOS** - for Apple Watch
- **visionOS** - for Apple Vision Pro
- **HarmonyOS** - for HarmonyOS
- **Windows** - for Windows
- **Windows Phone** - for Windows Phone
- **Linux** - for Linux
- **Unix** - for Unix
- **webOS** - for webOS
- **Tizen** - for Tizen
- **Roku** - for Roku
- **Amazon Fire TV** - for Amazon Fire TV
- **BlackBerry** - for BlackBerry
- **Symbian** - for Symbian
- **BeOS** - for BeOS
- **QNX** - for QNX
- **os/2** - for OS/2
- **Open BSD** - for Open BSD
- **Sun OS** - for Sun OS
- **Unity Editor** - for the Unity editor
- **SearchBot** - for SearchBots
- **Unknown** - if the operating system is unknown

### Networking and Params

A manual metrics request is formed like:

```text
metrics : metrics formed like json object
```

Metrics requests are sent to the **"/i"** endpoint, through the **request queue**.

```text
curl --request POST \
  --url 'https://YOUR_SERVER/i' \
  --data 'metrics={"_os":"Android","_os_version":"14","_device":"Pixel 8","_device_type":"mobile","_manufacturer":"Google","_resolution":"1080x2400","_density":"XHDPI","_locale":"en_US","_app_version":"2.1","_carrier":"Vodafone","_has_hinge":"false"}'

# and if you are sending with begin session add following parameter
# --data 'begin_session=1'
```

### Storage

Metrics are not stored. They are collected from the device every time they are needed. Only the metric overrides provided in the config are kept in memory.

### Consent

Metrics need the "metrics" consent wherever they are sent, in addition to the consent of the feature that sends them:

- A session start carries metrics only with both the "sessions" and the "metrics" consent. With "sessions" alone, the begin_session request is sent without metrics.
- A remote config fetch carries metrics only with the "metrics" consent; the fetch itself needs "remote-config".
- The health check carries `_app_version` only with the "metrics" consent; the health check itself needs no consent.
- Manual metrics (`recordMetrics`) need the "metrics" consent.

The `_ua` that a browser SDK adds to every request needs no consent, because the browser sends the same user agent in the header of every request anyway.
