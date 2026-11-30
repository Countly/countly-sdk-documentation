---
title: "Android (23.06) > User Profiles"
id: 23228065459353
url: https://support.countly.com/hc/en-us/articles/23228065459353-Android-23-06
section: "SDK Archive"
edited_at: 2026-05-19T12:57:49Z
page: ../android-23-06.md
---

## User Profiles

Available with Enterprise Edition, User Profiles is a tool that helps you identify users, their devices, event timelines, and application crash information. User Profiles may contain any information you either collect or is collected automatically by the Countly SDK.

You may send user-related information to Countly and let the Countly dashboard show and segment this data. You may also send a notification to a group of users. For more information about User Profiles, review [this documentation](https://support.count.ly/hc/en-us/articles/4403281285913-User-Profiles).

You would call `Countly.sharedInstance().userProfile().`to see the available functionality for modifying user properties.

The usual workflow would include calling `Countly.sharedInstance().userProfile().setProperty(key, value)`function in order to provide information regarding the current user. These can either be the predefined fields or any custom fields you would want to set. After you have provided the user profile information, you must save it by calling `Countly.userData.save()`. This would then create a request and send it to the server.

```java
// Update the user profile with multiple values
Map<String, Object> userInformation = new HashMap<>();
// Set user information
// ...

Countly.sharedInstance().userProfile().setProperties(userInformation);
Countly.sharedInstance().userProfile().save();

//Update the user profile by setting multiple values in a map
Map<String, String> setValues = new HashMap<>();
// Set user information in the map
// ...
Countly.sharedInstance().userProfile().setProperties(setValues);
Countly.sharedInstance().userProfile().save();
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
//insert value to array which can have duplocates
Countly.sharedInstance().userProfile().push("type", "morning");
//remove value from array
Countly.sharedInstance().userProfile().pull("type", "morning");

//send provided values to server
Countly.sharedInstance().userProfile().save();
```

In the end, always call **Countly.sharedInstance().userProfile().save()** to send them to the server.

### Orientation Tracking

To record your applications orientation changes, you need to enable it on your init object like:

```
config.setTrackOrientationChanges(true);
```

You need to add this to all of your activities where you want to track orientation:

```
android:configChanges="orientation|screenSize"
```

Inside of your manifest, it would look something like this:

```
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
