---
title: "Flutter > User Location"
id: 360037944212
url: https://support.countly.com/hc/en-us/articles/360037944212-Flutter
section: "SDK Specs"
edited_at: 2026-12-02T01:37:51Z
page: ../flutter.md
---

## User Location

> [!NOTE]
> **Platform Info**
> The Web platform does not send GPS coordinates. It sends only the country code, city and IP address.

Countly allows you to send geolocation-based push notifications to your users. By default, the Countly Server uses the GeoIP database to deduce a user's location.

### Set User Location

If your app has a different way of detecting location, you may send this information to the Countly Server by using the `setLocation` of `CountlyConfig` during init or`setUserLocation` method after init.

When setting user location information, you would be setting these values:

- `countryCode` a string in ISO 3166-1 alpha-2 format country code
- `city` a string specifying city name
- `gpsCoordinates` a string comma-separated latitude and longitude
- `ipAddress` a string specifying an IP address in IPv4 or IPv6 formats

All values are optional, but at least one should be set.

```java
// Example for setLocation
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.setLocation(countryCode: 'TR', city: 'Istanbul', gpsCoordinates: '41.0082,28.9784', ipAddress: '10.2.33.12');
```

Geolocation recording methods may also be called at any time after the Countly SDK has started. To do so, use the `setUserLocation` method as shown below.

```java
// Example for setUserLocation
Countly.setUserLocation(countryCode: 'TR', city: 'Istanbul', gpsCoordinates: '41.0082,28.9784', ipAddress: '10.2.33.12');
```

### Disable Location

To erase any cached location data from the device and stop further location tracking, use the following method. Note that if after disabling location, the `setUserLocation` is called with any non-null value, tracking will resume.

```java
//disable location tracking
Countly.disableLocation();
```
