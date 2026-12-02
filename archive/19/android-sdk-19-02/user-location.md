---
title: "Android SDK (19.02) > User location"
id: 360038842151
url: https://support.countly.com/hc/en-us/articles/360038842151-Android-SDK-19-02
section: "SDK Archive"
edited_at: 2026-12-01T10:10:33Z
page: ../android-sdk-19-02.md
---

## User location

While integrating this SDK into your application, you might want to track your user location. You could use this information to better know your apps user base or to send them tailored push notifications based on their coordinates. There are 4 fields that can be provided:

- country code in the 2 letter iso standard
- city name (has to be set together with country code)
- Comma separate latitude and longitude values, for example "56.42345,123.45325"
- ip address of your user

```java
//set user location
String countryCode = "us";
String city = "Houston";
String latitude = "29.634933";
String longitude = "-95.220255";
String ipAddress = null;

Countly.sharedInstance().setLocation(countryCode, city, latitude + "," + longitude, ipAddress);
```

When those values are set, they will be sent every time when initiating a session. If they are set after a session was initiated, a separate request will also be sent. Except for ip address, because Countly Server processes ip address only when starting a session.

If you don't want to set specific fields, set them to null.

Users might want to opt out of location tracking. To do that, call:

```java
//disable location
Countly.sharedInstance().disableLocation();
```

It will erase cached location data from device and stop further tracking.

If, after disabling location, "setLocation" is called with any non null value, tracking will resume.
