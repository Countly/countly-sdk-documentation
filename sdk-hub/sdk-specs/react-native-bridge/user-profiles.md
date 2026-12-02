---
title: "React Native (Bridge) > User Profiles"
id: 360037813231
url: https://support.countly.com/hc/en-us/articles/360037813231-React-Native-Bridge
section: "SDK Specs"
edited_at: 2026-12-02T05:24:20Z
page: ../react-native-bridge.md
---

## User Profiles

> [!NOTE]
> User Profiles is a [Countly Enterprise](https://countly.com/enterprise) plugin and built-in [Flex](https://countly.com/flex).

You can provide Countly any details about your users. This will allow you to distinguish the user on the "User Profiles" tab beyond the device ID of the user. For more information, please check the [User Profiles documentation](https://support.countly.com/hc/en-us/articles/4403281285913-User-Profiles).

While the device ID serves as the unique identifier for a user—much like DNA—the User Profile functions as the 'attire' that provides a more personalized, human-readable distinction between users. The backend relies solely on the device ID for identification purposes. However, User Properties allow you to customize and differentiate users in a more meaningful way. Importantly, modifying the User Properties does not affect the underlying user data or their historical information.

### Setting User Properties

> [!WARNING]
> If a property is set as an empty string, it will be deleted on the server side.

#### During Initialization

If possible, set user properties during initialization. The SDK then saves them and sends them right after init:

```javascript
const countlyConfig = new CountlyConfig("https://your.server.ly", "YOUR_APP_KEY");
countlyConfig.setUserProperties({
  "username": "USER_NAME",
  "email": "USER_EMAIL",
  "customProperty": "custom value",
});
await Countly.initWithConfig(countlyConfig);
```

The keys name, username, email, organization, phone, picture, picturePath, gender and byear set the predefined properties, and every other key sets a custom property. Values can be texts, numbers, booleans, or lists of those. Other values are skipped with a warning.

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
| byear | int | User's year of birth as integer |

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
Countly.userData.pushUniqueValue("type", "morning");//insert value to array of unique values
Countly.userData.pushValue("type", "morning");//insert value to array which can have duplicates
Countly.userData.pullValue("type", "morning");//remove value from array
```

`setProperty` sets a predefined property, such as "email", when you give its key, and a custom property for any other key. `incrementBy`, `multiply`, `saveMax` and `saveMin` take whole numbers from -2147483648 to 2147483647. They refuse decimals and larger numbers with an error message.
