---
title: "Flutter (20.11.0) > User Location"
id: 4409295642137
url: https://support.countly.com/hc/en-us/articles/4409295642137-Flutter-20-11-0
section: "SDK Archive"
edited_at: 2026-05-19T16:04:16Z
page: ../flutter-20-11-0.md
---

## User Location

Countly allows you to send geolocation-based push notifications to your users. By default, the Countly Server uses the GeoIP database to deduce a user's location.

### Set User Location

If your app has a different way of detecting location, you may send this information to the Countly Server by using the `setLocationInit` or`setLocation` methods.

We recommend using the `setLocationInit` method before initialization to sent location. This includes:

- `countryCode` a string in ISO 3166-1 alpha-2 format country code
- `city` a string specifying city name
- `location` a string comma-separated latitude and longitude
- `IP` a string specifying an IP address in IPv4 or IPv6 formats

```javascript
// Example for setLocationInit
Countly.setLocationInit("TR", "Istanbul", "41.0082,28.9784", "10.2.33.12");
```

Geolocation recording methods may also be called at any time after the Countly SDK has started.
To do so, use the `setLocation` method as shown below.

```javascript
// Example for setLocation
Countly.setLocation(latitude, longitude);
```

### Disable Location

To erase any cached location data from the device and stop further location tracking, use the following method. Note that if after disabling location, the `setLocation` is called with any non-null value, tracking will resume.

```javascript
//disable location tracking
Countly.disableLocation();
```
