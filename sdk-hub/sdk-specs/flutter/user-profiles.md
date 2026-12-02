---
title: "Flutter > User Profiles"
id: 360037944212
url: https://support.countly.com/hc/en-us/articles/360037944212-Flutter
section: "SDK Specs"
edited_at: 2026-12-02T01:37:51Z
page: ../flutter.md
---

## User Profiles

Using the following calls, you can set key/value to the visitors user profile. After you send user data, it can be viewed under the User Profiles menu.

Note that this feature is available only for Enterprise Edition.

You would call `Countly.instance.userProfile.` to see the available functionality for modifying user properties.

If a property is set as an empty string, it will be deleted from the user on the server side.

### Setting User profile values during init

If possible set user properties during initialization. This way they would be sent shortly after the SDK initialization.

Using the following call, you can set both the predefined and the custom user properties during initialization:

```java
var userProperties = {
  "customProperty": "custom Value",
  "username": "USER_NAME",
  "email": "USER_EMAIL"
};
CountlyConfig config = CountlyConfig(SERVER_URL, APP_KEY);
config.setUserProperties(userProperties);
```

### Setting User profile values

The following calls can be used after init.

If you want to set a single property, you can call `Countly.instance.userProfile.setProperty(key, value)`

```java
Countly.instance.userProfile.setProperty("specialProperty", "value");
```

If you want to set multiple properties at the same time, you can use: `Countly.instance.userProfile.setUserProperties(userProperties)`

```java
// example for setting user data
Map<String, Object> userProperties= {
  "name": "Nicola Tesla",
  "username": "nicola",
  "email": "info@nicola.tesla",
  "organization": "Trust Electric Ltd",
  "phone": "+90 822 140 2546",
  "picture": "https://example.com/avatar.jpg",
  "picturePath": "",
  "gender": "M", // "F"
  "byear": "1919",
  "special_value": "something special"
};
Countly.instance.userProfile.setUserProperties(userProperties);
```

`setProperty` sets a predefined property, such as "email", when you give its key, and a custom property for any other key. Before the SDK sends user properties, it sends the events that were recorded until then.

SDK caches set properties, bundles them and sends to the server when necessary with minimum amount of network requests. However if you want to manually decide when to create a request you must save it by calling `Countly.instance.userProfile.save()`. This would then create a request and send it to the server.

If you changed your mind and want to clear the currently prepared values, call `Countly.instance.userProfile.clear()`before calling "save".

### Modifying custom data

Additionally, you can do different manipulations on your custom data values, like increment current value on the server or store an array of values under the same property.

Below is the list of available methods:

```java
//increment used value by 1
Countly.instance.userProfile.increment("increment");
//increment used value by provided value
Countly.instance.userProfile.incrementBy("incrementBy", 10);
//multiply value by provided value
Countly.instance.userProfile.multiply("multiply", 20);
//save maximal value
Countly.instance.userProfile.saveMax("saveMax", 100);
//save minimal value
Countly.instance.userProfile.saveMin("saveMin", 50);
//set value if it does not exist
Countly.instance.userProfile.setOnce("setOnce", 200);

//insert value to array of unique values
Countly.instance.userProfile.pushUnique("type", "morning");
//insert value to array which can have duplicates
Countly.instance.userProfile.push("type", "morning");
//remove value from array
Countly.instance.userProfile.pull("type", "morning");
```

### Orientation Tracking

In Android and iOS, the SDK records the orientation of the device and its changes by default. To stop this, use:

```java
config.setTrackOrientationChanges(false);
```
