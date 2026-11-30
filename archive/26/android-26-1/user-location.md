---
title: "Android (26.1) > User Location"
id: 31949019678108
url: https://support.countly.com/hc/en-us/articles/31949019678108-Android-26-1
section: "SDK Archive"
edited_at: 2026-11-19T10:08:37Z
page: ../android-26-1.md
---

## User Location

While integrating this SDK into your application, you might want to track your user location. You could use this information to better know your app’s user base or to send them tailored push notifications based on their coordinates. There are 4 fields that may be provided:

- Country code in the two-letter, ISO standard
- City name (must be set together with the country code)
- Latitude and longitude values separated by a comma, e.g. "56.42345,123.45325"
- Your user’s IP address

### Setting Location

During init you can set location info that will be sent during the start of the user session:

```java
config.setLocation(countryCode, city, gpsCoordinates, ipAddress);
```

Note that the ipAddress will only be updated if set through the init process.

```java
//set user location
String countryCode = "us";
String city = "Houston";
String latitude = "29.634933";
String longitude = "-95.220255";
String ipAddress = null;

Countly.sharedInstance().location().setLocation(countryCode, city, latitude + "," + longitude, ipAddress);
```

When those values are set, a separate request will be created to send them sent. Except for ip address, because Countly Server processes IP address only when starting a session.

If you don't want to set specific fields, set them to null.

### Disabling Location

Also during init, you can disable location:

```java
config.setDisableLocation();
```

Users might want to opt-out of location tracking. To do so, call:

```java
//disable location
Countly.sharedInstance().location().disableLocation();
```

This action will erase the cached location data from the device and the server.
