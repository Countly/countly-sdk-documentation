---
title: "Flutter (20.04.2) > Optional parameters during initialization"
id: 900005264923
url: https://support.countly.com/hc/en-us/articles/900005264923-Flutter-20-04-2
section: "SDK Archive"
edited_at: 2026-05-19T16:04:48Z
page: ../flutter-20-04-2.md
---

## Optional parameters during initialization

You can provide optional parameters that will be used during begin_session request. They must be set right after the `init` function so that they are set before the request is sent to the server. To set them, use the `setOptionalParametersForInitialization` function. If you want to set those optional parameters, this function has to be called every time the app starts. If you don't want to set one off those values, leave that field `null`.

The optional parameters are:

- Country code: ISO Country code for the user's country
- City: Name of the user's city
- Location: Comma separate latitude and longitude values, for example "56.42345,123.45325"
- Your user’s IP address

```javascript
//setting optional parameters
Map<String, Object> options = {
    "city": "Tampa",
    "country": "US",
    "latitude": "28.006324",
    "longitude": "-82.7166183",
    "ipAddress": "255.255.255.255"
};
Countly.setOptionalParametersForInitialization(options);

//and then call the below code
Countly.init(this, "https://YOUR_SERVER", "YOUR_APP_KEY", "YOUR_DEVICE_ID")
```
