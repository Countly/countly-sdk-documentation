---
title: "Flutter  (22.02.0) > User Profiles"
id: 15911440344601
url: https://support.countly.com/hc/en-us/articles/15911440344601-Flutter-22-02-0
section: "SDK Archive"
edited_at: 2026-05-19T16:02:47Z
page: ../flutter-22-02-0.md
---

## User Profiles

Using the following calls, you can set key/value to the visitors user profile. After you send user data, it can be viewed under the User Profiles menu.

Note that this feature is available only for Enterprise Edition.

### Setting User profile values during init

We recommend to set the user properties during initialization. This way they would be reflected when the session is started shortly.

Using the following call, you can set both the predefined and the custom user properties during initialization:

```javascript
var userProperties = {
    ‘customProperty’: ‘custom Value’,
    ‘username’: ‘USER_NAME’,
    ‘email’: ‘USER_EMAIL’
};
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.setUserProperties(userProperties);
```

### Setting Predefined Values

If you want to set the user data after init, you can use `Countly.setUserData(USER_DATA);`

Using the call you can only set the following predefined keys.

```javascript
// example for setting user data
Map<String, Object> options = {
    "name": "Nicola Tesla",
    "username": "nicola",
    "email": "info@nicola.tesla",
    "organization": "Trust Electric Ltd",
    "phone": "+90 822 140 2546",
    "picture": "http://images2.fanpop.com/images/photos/3300000/Nikola-Tesla-nikola-tesla-3365940-600-738.jpg",
    "picturePath": "",
    "gender": "M", // "F"
    "byear": "1919",
};
Countly.setUserData(options);
```

### Modifying custom data

Additionally, you can do different manipulations on your custom data values, like increment current value on the server or store an array of values under the same property.

Below is the list of available methods:

```javascript
//set one custom properties
Countly.setProperty("setProperty", "My Property");
//increment used value by 1
Countly.increment("increment");
//increment used value by provided value
Countly.incrementBy("incrementBy", 10);
//multiply value by provided value
Countly.multiply("multiply", 20);
//save maximal value
Countly.saveMax("saveMax", 100);
//save minimal value
Countly.saveMin("saveMin", 50);
//set value if it does not exist
Countly.setOnce("setOnce", 200);

//insert value to array of unique values
Countly.pushUniqueValue("type", "morning");;
//insert value to array which can have duplocates
Countly.pushValue("type", "morning");
//remove value from array
Countly.pullValue("type", "morning");
```
