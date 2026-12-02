---
title: "Android > User Profiles"
id: 360037754031
url: https://support.countly.com/hc/en-us/articles/360037754031-Android
section: "SDK Specs"
edited_at: 2026-12-02T01:37:46Z
page: ../android.md
---

## User Profiles

> [!NOTE]
> User Profiles is a [Countly Enterprise](https://countly.com/enterprise) plugin and built-in [Flex](https://countly.com/flex).

User Profiles is a tool for identifying users, their devices, event timelines, and application crash information. It may contain any information you collect or that is collected automatically by the Countly SDK.

You may send user-related information to Countly and let the Countly Dashboard show and segment this data. You may also send a notification to a group of users. For more information about User Profiles, review [this documentation](https://support.countly.com/hc/en-us/articles/4403281285913)

### Setting User Properties

In the SDK, the typical workflow involves using the following methods to provide information about the current user:

```java
// Provide multiple properties at once within a map
Countly.sharedInstance().userProfile().setProperties(Map<String, Object> userProperties);

// Provide single user property as key and value
Countly.sharedInstance().userProfile().setProperty(String key, Object value);
```

These methods allow you to set predefined fields or any custom fields you wish to include. While saving User Profile data by calling `Countly.sharedInstance().userProfile().save()` is not mandatory; if required, manually saving User Profile data by that call can still be applied. Recorded User Profile data is automatically sent when:

- An event is recorded
- A session update occurs
- The device ID changes

The keys for predefined user data fields are as follows:

| Key | Type | Description |
|---|---|---|
| name | String | User's full name |
| username | String | User's nickname |
| email | String | User's email address |
| organization | String | User's organization name |
| phone | String | User's phone number |
| picture | String | URL to avatar or profile picture of the user |
| picturePath | String | Local path to the user's avatar or profile picture |
| gender | String | User's gender as M for male and F for female |
| byear | int | User's year of birth as integer |

Using "" for strings or a negative number for 'byear' will effectively delete that property.

When providing properties, the following primitive data types are supported: "String," "Integer," "Double," and "Boolean." Additionally, arrays, Lists, and JSONArrays composed of these primitive types are also supported. Please note that no other data types will be recorded.

```java
// Update the user profile with multiple values
Map<String, Object> userInformation = new HashMap<>();
userInformation.put("byear", 2024);
userInformation.put("name", "Beduk");
userInformation.put("level", 56);
userInformation.put("languages", new String[] { "en", "de", "fr" });
userInformation.put("sub_names", Arrays.asList("John", "Doe", "Jane"));
userInformation.put("tags", new JSONArray(Arrays.asList("tag1", "tag2", "tag3")));
// Set user information
// ...

Countly.sharedInstance().userProfile().setProperties(userInformation);
Countly.sharedInstance().userProfile().save();
```

**You may use any key values to be stored and displayed on your Countly backend for custom user properties.** **Note: keys with . or $ symbols will have those symbols removed.**

### Modifying Data

Additionally, you may perform different manipulations on your custom data values, such as incrementing the current value on a server or storing an array of values under the same property.

You will find the list of available methods below:

```java
//set one custom properties
Countly.sharedInstance().userProfile().setProperty("test", "test");
//increment used value by 1
Countly.sharedInstance().userProfile().increment("used");
//increment used value by provided value
Countly.sharedInstance().userProfile().incrementBy("used", 2);
//multiply value by provided value
Countly.sharedInstance().userProfile().multiply("used", 3);
//save maximal value
Countly.sharedInstance().userProfile().saveMax("highscore", 300);
//save minimal value
Countly.sharedInstance().userProfile().saveMin("best_time",60);
//set value if it does not exist
Countly.sharedInstance().userProfile().setOnce("tag", "test");
//insert value to array of unique values
Countly.sharedInstance().userProfile().pushUnique("type", "morning");
//insert value to array which can have duplicates
Countly.sharedInstance().userProfile().push("type", "morning");
//remove value from array
Countly.sharedInstance().userProfile().pull("type", "morning");

//send provided values to server
Countly.sharedInstance().userProfile().save();
```

To drop the property changes that you made but did not save yet:

```java
Countly.sharedInstance().userProfile().clear();
```

### Orientation Tracking

Tracking of orientation changes is enabled by default. To stop recording your application's orientation changes, you need to disable it on your init object like:

```java
config.setTrackOrientationChanges(false);
```

You need to add this to all of your activities where you want to track orientation:

```java
android:configChanges="orientation|screenSize"
```

Inside of your manifest, it would look something like this:

```java
<activity
  android:name=".ActivityExample"
  android:label="@string/activity_name"
  android:configChanges="orientation|screenSize">
</activity>
```

To finish your setup for orientation tracking, you need to provide an application class to the config object via "setApplication." This will automatically catch orientation changes for all activities connected to the given application class.

Otherwise, you must set up the Android callback to "onConfigurationChanged." In those, you would have to call "Countly.sharedInstance().onConfigurationChanged(newConfig)". You may set it up similarly to this:

```java
@Override
public void onConfigurationChanged (Configuration newConfig){
  super.onConfigurationChanged(newConfig);
  Countly.sharedInstance().onConfigurationChanged(newConfig);
}
```
