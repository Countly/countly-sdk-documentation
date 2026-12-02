---
title: "Windows (26.1) > User Location"
id: 32244401711516
url: https://support.countly.com/hc/en-us/articles/32244401711516-Windows-26-1
section: "SDK Archive"
edited_at: 2026-12-01T10:09:41Z
page: ../windows-26-1.md
---

## User Location

While integrating this SDK into your application, you might want to track your user location. You could use this information to better know your app's user base. There are 4 fields that can be provided:

- Country code (two-letter ISO standard).
- City name (must be set together with the country code).
- Latitude and longitude values separated by a comma, e.g., "56.42345,123.45325".
- Your user's IP address.

### Setting Location

> [!WARNING]
> Note that the IP address will only be updated if it was set during the init process.

During init, you can set location info in the configuration:

```csharp
config.SetLocation(countryCode, city, gpsCoordinates, ipAddress);
```

After SDK initialization, this location info will be sent to the server at the start of the user session. Use `SetLocation` method to disable or set the location at any time after the SDK Init call.

For example:

```csharp
//set user location
String gpsLocation = "63.445821, 10.898868";
String ipAddress = "13.56.33.12";
String country_code = "us";
String city = null;

Countly.Instance.SetLocation(gpsLocation, ipAddress, country_code, city);
```

If there are fields you do not want to set, set them to null. If you are going to reset a field, set it to an empty string.

If no location is provided, it will be approximated by using GeoIP.

### Disabling Location

Users might want to opt-out of location tracking. To do so call:

```csharp
//disable location tracking
Countly.Instance.DisableLocation();
```

This will also erase all location info server side.
