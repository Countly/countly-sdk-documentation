---
title: "React Native (Bridge) (25.4) > User Profiles"
id: 27234449361436
url: https://support.countly.com/hc/en-us/articles/27234449361436-React-Native-Bridge-25-4
section: "SDK Archive"
edited_at: 2026-11-03T19:15:26Z
page: ../react-native-bridge-25-4.md
---

## User Profiles

> [!NOTE]
> User Profiles is a [Countly Enterprise](https://countly.com/enterprise) plugin and built-in [Flex](https://countly.com/flex).

You can provide Countly any details about your users. This will allow you to distinguish the user on the "User Profiles" tab beyond the device ID of the user. For more information, please check the [User Profiles documentation](https://support.count.ly/hc/en-us/articles/4403281285913-User-Profiles).

While the device ID serves as the unique identifier for a user—much like DNA—the User Profile functions as the 'attire' that provides a more personalized, human-readable distinction between users. The backend relies solely on the device ID for identification purposes. However, User Properties allow you to customize and differentiate users in a more meaningful way. Importantly, modifying the User Properties does not affect the underlying user data or their historical information.

### Setting User Properties

> [!WARNING]
> If a property is set as an empty string, it will be deleted on the server side.

#### Custom Values

Custom user properties are any arbitrary values that you would like to store under your user's profile.

```javascript
var data = {};

data.customValueA = "customVal_1";
data.customValueB = "customVal_2";
// ...

Countly.setUserData(data);
```

#### Predefined Values

Predefined user properties are a set of default keys that are commonly used in visitor data collection.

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
| gender | String | User's gender |
| byear | Number | User's year of birth as integer |

Bellow you can see how these can be set:

```javascript
var options = {};

options.name = "Nicola Tesla";
options.username = "nicola";
options.email = "info@nicola.tesla";
options.organization = "Trust Electric Ltd";
options.phone = "+90 822 140 2546";
options.picture = "http://www.trust.electric/images/people/nicola.png";
options.picturePath = "";
options.gender = "M";
options.byear = 1919;

Countly.setUserData(options);
```

### Modifying Data

Additionally, you can modify these custom values in various ways like increasing a number, pushing new values to an array, etc. You can see the whole range of operations below.

```javascript
Countly.userData.setProperty("keyName", "keyValue"); //set custom property
Countly.userData.setOnce("keyName", 200); //set custom property only if property does not exist
Countly.userData.increment("keyName"); //increment value in key by one
Countly.userData.incrementBy("keyName", 10); //increment value in key by provided value
Countly.userData.multiply("keyName", 20); //multiply value in key by provided value
Countly.userData.saveMax("keyName", 100); //save max value between current and provided
Countly.userData.saveMin("keyName", 50); //save min value between current and provided
Countly.userData.setOnce("setOnce", 200);//insert value to array of unique values
Countly.userData.pushUniqueValue("type", "morning");//insert value to array of unique values
Countly.userData.pushValue("type", "morning");//insert value to array which can have duplicates
Countly.userData.pullValue("type", "morning");//remove value from array
```

### Bulk User Data Operations

The SDK also provides a `userDataBulk` interface that allows you to batch multiple user data modifications and send them all at once. This is useful when you need to update several properties together efficiently. Unlike the `userData` interface where each call sends data immediately, with `userDataBulk` changes are collected locally and only sent when you call `save()`.

#### Setting User Properties in Bulk

You can set both predefined and custom user properties in a single call:

```javascript
Countly.userDataBulk.setUserProperties({
  name: "Nicola Tesla",
  username: "nicola",
  email: "info@nicola.tesla",
  organization: "Trust Electric Ltd",
  phone: "+90 822 140 2546",
  picture: "http://www.trust.electric/images/people/nicola.png",
  gender: "M",
  byear: 1919,
  custom: {
    "customKey1": "customValue1",
    "customKey2": "customValue2"
  }
});

// Send the bulk data to server
Countly.userDataBulk.save();
```

#### Modifying Data in Bulk

You can use the same modification operations available in `userData`, but batched together and sent with a single `save()` call:

```javascript
Countly.userDataBulk.setProperty("keyName", "keyValue"); //set custom property
Countly.userDataBulk.setOnce("keyName", 200); //set only if property does not exist
Countly.userDataBulk.increment("keyName"); //increment value by one
Countly.userDataBulk.incrementBy("keyName", 10); //increment value by provided amount
Countly.userDataBulk.multiply("keyName", 20); //multiply value by provided amount
Countly.userDataBulk.saveMax("keyName", 100); //save max value between current and provided
Countly.userDataBulk.saveMin("keyName", 50); //save min value between current and provided
Countly.userDataBulk.pushUniqueValue("type", "morning"); //add to array of unique values
Countly.userDataBulk.pushValue("type", "morning"); //add to array (allows duplicates)
Countly.userDataBulk.pullValue("type", "morning"); //remove value from array

// Send the bulk data to server
Countly.userDataBulk.save();
```

> [!NOTE]
> Remember to call `Countly.userDataBulk.save()` after setting all the desired properties to send the data to the server.
