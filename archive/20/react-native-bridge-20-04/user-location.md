---
title: "React Native (Bridge) (20.04) > User Location"
id: 900003765726
url: https://support.countly.com/hc/en-us/articles/900003765726-React-Native-Bridge-20-04
section: "SDK Archive"
edited_at: 2026-05-19T16:00:54Z
page: ../react-native-bridge-20-04.md
---

## User Location

Countly allows you to send GeoLocation-based push notifications to your users. By default, the Countly Server uses the GeoIP database to deduce a user's location. However, if your app has a better way of detecting location, you may send this information to the Countly Server by using the `setLocationInit` or`setLocation` method.

> [!NOTE]
> **Minimum Countly SDK Version**
>
> `setLocationInit` feature is only supported by the minimum SDK version 20.04.7.

Recommended using `setLocationInit` method before initialization to sent location. This include:

- `countryCode` a string in ISO 3166-1 alpha-2 format country code
- `city` a string specifying city name
- `location` a string comma separated latitude and longitude
- `IP` a string specifying an IP address in IPv4 or IPv6 format

```
var countryCode = "us"; 
var city = "Houston"; 
var latitude = "29.634933"; 
var longitude = "-95.220255"; 
var ipAddress = "103.238.105.167"; 

Countly.setLocationInit(countryCode, city, latitude + "," + longitude, ipAddress);
```

GeoLocation info recording methods may also be called at any time after the Countly SDK has started.
Use this `setLocation` method

```
var countryCode = "us"; 
var city = "Houston"; 
var latitude = "29.634933"; 
var longitude = "-95.220255"; 
var ipAddress = "103.238.105.167"; 

Countly.setLocation(countryCode, city, latitude + "," + longitude, ipAddress);
```

The following will erase any cached location data from the device and stop further location tracking.

If, after disabling location, the `setLocation`is called with any non-null value, tracking will resume.

```javascript
//disable location tracking
Countly.disableLocation();
```
