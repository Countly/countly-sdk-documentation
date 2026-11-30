---
title: "React Native (Bridge) (22.06) > User Location"
id: 17931615262745
url: https://support.countly.com/hc/en-us/articles/17931615262745-React-Native-Bridge-22-06
section: "SDK Archive"
edited_at: 2026-05-19T15:56:41Z
page: ../react-native-bridge-22-06.md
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
var countryCode = "us";
var city = "Houston";
var latitude = "29.634933";
var longitude = "-95.220255";
var ipAddress = "103.238.105.167";

Countly.setLocationInit(countryCode, city, latitude + "," + longitude, ipAddress);
```

Geolocation recording methods may also be called at any time after the Countly SDK has started. To do so, use the `setLocation` method as shown below.

```javascript
// Example for setLocation
var countryCode = "us";
var city = "Houston";
var latitude = "29.634933";
var longitude = "-95.220255";
var ipAddress = "103.238.105.167";

Countly.setLocation(countryCode, city, latitude + "," + longitude, ipAddress);
```

### Disable Location

To erase any cached location data from the device and stop further location tracking, use the following method. Note that if after disabling location, the `setLocation`is called with any non-null value, tracking will resume.

```javascript
//disable location tracking
Countly.disableLocation();
```
