---
title: "Android (22.06) > User Profiles"
id: 15806696414745
url: https://support.countly.com/hc/en-us/articles/15806696414745-Android-22-06
section: "SDK Archive"
edited_at: 2026-07-01T20:27:54Z
page: ../android-22-06.md
---

## User Profiles

Available with Enterprise Edition, User Profiles is a tool that helps you identify users, their devices, event timelines, and application crash information. User Profiles may contain any information you either collect or is collected automatically by the Countly SDK.

You may send user-related information to Countly and let the Countly dashboard show and segment this data. You may also send a notification to a group of users. For more information about User Profiles, review [this documentation](http://resources.count.ly/docs/user-profiles).

You must call the `Countly.userData.setUserData` function in order to provide information regarding the current user. You may call this function by providing a bundle of only the predefined fields, or you may call this function while also providing a second bundle of fields with your custom keys. After you have provided the user profile information, you must save it by calling `Countly.userData.save()`.

```java
//Update the user profile using only predefined fields
Map<String, String> predefinedFields = new HashMap<>();
Countly.userData.setUserData(predefinedFields);
Countly.userData.save()

//Update the user profile using predefined and custom fields
Map<String, String> predefinedFields = new HashMap<>();
Map<String, String> customFields = new HashMap<>();
Countly.userData.setUserData(predefinedFields, customFields);
Countly.userData.save()
```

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
| byear | String | User's year of birth as integer |

Using "" for strings or a negative number for 'byear' will effectively delete that property.

**You may use any key values to be stored and displayed on your Countly backend for custom user properties.** **Note: keys with . or $ symbols will have those symbols removed.**

### Modifying Data

Additionally, you may perform different manipulations on your custom data values, such as incrementing the current value on a server or storing an array of values under the same property.

You will find the list of available methods below:

```java
//set one custom properties
Countly.userData.setProperty("test", "test");
//increment used value by 1
Countly.userData.increment("used");
//increment used value by provided value
Countly.userData.incrementBy("used", 2);
//multiply value by provided value
Countly.userData.multiply("used", 3);
//save maximal value
Countly.userData.saveMax("highscore", 300);
//save minimal value
Countly.userData.saveMin("best_time",60);
//set value if it does not exist
Countly.userData.setOnce("tag", "test");
//insert value to array of unique values
Countly.userData.pushUniqueValue("type", "morning");
//insert value to array which can have duplocates
Countly.userData.pushValue("type", "morning");
//remove value from array
Countly.userData.pullValue("type", "morning");

//send provided values to server
Countly.userData.save();
```

In the end, always call **Countly.userData.save()** to send them to the server.

### Orientation Tracking

To record your applications orientation changes, you need to enable it on your init object like:

```java
config.setTrackOrientationChanges(true);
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

To finish your setup for orientation tracking, you need to set up the android callback for "onConfigurationChanged". In those you would have to call "Countly.sharedInstance().onConfigurationChanged(newConfig)". You may set it up similarly to this:

```java
@Override
public void onConfigurationChanged (Configuration newConfig){
    super.onConfigurationChanged(newConfig);
    Countly.sharedInstance().onConfigurationChanged(newConfig);
}
```
