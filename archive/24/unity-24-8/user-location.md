---
title: "Unity (24.8) > User Location"
id: 32872509785116
url: https://support.countly.com/hc/en-us/articles/32872509785116-Unity-24-8
section: "SDK Archive"
edited_at: 2026-12-27T20:14:43Z
page: ../unity-24-8.md
---

## User Location

While integrating this SDK into your application, you might want to track your user location. You could use this information to better know your app’s user base. There are 4 fields that can be provided:

- Country code (two-letter ISO standard).
- City name (must be set together with the country code).
- Latitude and longitude values separated by a comma, e.g. "56.42345,123.45325".
- Your user’s IP address.

### Setting Location

During init, you can set location info in the configuration:

```csharp
config.SetLocation(countryCode, city, gpsCoordinates, ipAddress);
```

After SDK initialization, this location info will be sent to the server at the start of the user session.

Note that the IP address will only be updated if set through the init process.

Use `Countly.Location.` to disable or set the location at any time after the SDK Init call.

For example:

```csharp
string countryCode = "us";
string city = "Houston";
string latitude = "29.634933";
string longitude = "-95.220255";
string ipAddress = null;

Countly.Instance.Location.SetLocation(countryCode, city, latitude + "," + longitude, ipAddress);
```

When those values are set, a separate request will be created to send them. Except for IP address, because Countly server processes IP address only when starting a session.

If you don't want to set specific fields, set them to null.

### Disabling Location

Users might want to opt-out of location tracking. To do so, you can disable location during init:

```csharp
config.DisableLocation();
```

To disable location after SDK initialization, call:

```csharp
Countly.Instance.Location.DisableLocation();
```

These actions will erase the cached location data from the device and the server.

### Consent

This feature requires`Location` consent. If consent is not given and is required, no location information will be recorded. No reverse geo IP will be performed server side. SDK will behave as if location tracking is disabled.

If consent was given and then was removed, it will create a request that will clear location information server side.
