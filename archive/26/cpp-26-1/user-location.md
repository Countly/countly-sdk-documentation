---
title: "C++ (26.1) > User Location"
id: 29703740642716
url: https://support.countly.com/hc/en-us/articles/29703740642716-C-26-1
section: "SDK Archive"
edited_at: 2026-08-19T13:41:45Z
page: ../cpp-26-1.md
---

## User Location

While integrating this SDK into your application, you might want to track your user's location. You could use this information to learn more about your app’s user base. There are 4 fields that can be provided:

- Country code (two-letter ISO standard).
- City name (must be set together with the country code).
- Latitude and longitude values, separated by a comma e.g. "56.42345,123.45325".
- Your user’s IP address.

### Setting Location

During init, you may set location, and after the SDK initialization, this location info will be sent to the server at the start of the user session.

Example:

```cpp
string countryCode = "us";
string city = "Houston";
string latitude = "29.634933"; 
string longitude = "-95.220255"; 
string ipAddress = "192.168.0.1"; 

cly::Countly::getInstance().setLocation(countryCode, city, latitude + "," + longitude, ipAddress);
```

Note that the IP address would only be updated if it's set during the init process.

When these values are set after the SDK initialization, a separate request will be created to send them to the server. Except for the IP address, because Countly server can process an IP address only when starting a new session.

If you don't want to set specific fields, you should set them to empty.
