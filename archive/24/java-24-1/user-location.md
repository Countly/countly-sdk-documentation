---
title: "Java (24.1) > User Location"
id: 30154812116508
url: https://support.countly.com/hc/en-us/articles/30154812116508-Java-24-1
section: "SDK Archive"
edited_at: 2026-11-03T19:15:25Z
page: ../java-24-1.md
---

## User Location

You can track your users' location with Countly Java SDK. This information can then be used for various tasks in your Countly server, like creating cohorts or sending push notifications depending on the location. You can only provide these four parameters regarding a user's location:

- Country code in the two-letter, ISO standard, e.g. "en-US", "zh-CN"
- City name (must be set together with the country code), e.g. "Reykjavik"
- Latitude and longitude values, separated by a comma, e.g. "56.42345,123.45325"
- Your user’s IP address, e.g. "192.168.1.1"

### Setting Location

If you set the user location during SDK initialization it will be sent to the server during the start of the user session:

```java
config.setLocation(countryCode, city, gpsCoordinates, ipAddress);
```

As server side location calculations depends on the location info coming at the beginning of a user session, providing this info at init time is recommended.

If you get your users' location info after SDK initialization, you can still provide them with the following call:

```java
//set user location
String countryCode = "us";
String city = "Houston";
String latitude = "29.634933";
String longitude = "-95.220255";
String ipAddress = null; // IP address must only be provided during init.

Countly.instance().location().setLocation(countryCode, city, latitude + "," + longitude, ipAddress);
```

Here you if you don't want to set specific fields, you should set them to null.

When these values are set, a separate request will be created to send them to the server and these values would be cached for location tracking later, so at the start of the next user session they would be used in server side calculations.

### Disabling Location

To turn off location tracking during init, use this method. Otherwise the location tracking is enabled by default:

```java
config.disableLocation();
```

To turn off location tracking after init you can use this method:

```java
Countly.instance().location().disableLocation();
```

This action will erase the cached location data from the device and the server.
