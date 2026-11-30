---
title: "React Native (Bridge) (24.4.X) > User Profiles"
id: 18117888262044
url: https://support.countly.com/hc/en-us/articles/18117888262044-React-Native-Bridge-24-4-X
section: "SDK Archive"
edited_at: 2026-11-03T19:15:36Z
page: ../react-native-bridge-24-4-x.md
---

## User Profiles

> [!NOTE]
> User Profiles is a [Countly Enterprise](https://countly.com/enterprise) plugin and built-in [Flex](https://countly.com/flex).

You can provide Countly any details about your user or visitor. This will allow you to track each specific user on the "User Profiles" tab. For more information, please check the [User Profiles documentation](https://support.count.ly/hc/en-us/articles/4403281285913-User-Profiles).

User details can be sent to your Countly instance in two separate ways: bulk mode using `Countly.userDataBulk`, and singular mode using `Countly.userData`.

Bulk mode allows you to be more efficient and make multiple user profiles changes in a single network request. This allows you to minimize the traffic to your server. Just do note that after you have made the required changes, you need to call `Countly.userDataBulk.save()`for the changes to be bundled and sent.

Singular mode is more intended for ease of use. Every time a change is done through that interface, the SDK internally performs a "save" action silently and creates a separate request. If used too often, it would lead to bad performance.

**Note:** There is some inconsistency in underlying iOS and Android code when using the bulk mode. This problem surfaces when modifying the same key multiple times. For iOS it keeps the last value for a key on all push/pull user property calls, for Android it will try to combine them. For now the work around is that you need to call the “Countly.userDataBulk.save();” after every push/pull user property call. This does eliminate some of the potential gains of this mode, but it does result in the expected result server-side.

If a property is set as an empty string, it will be deleted on the server side.

### Setting User Properties

#### Custom Values

Custom user properties are any arbitrary values that you would like to store under your user's profile. These values can be internal IDs, registration dates or any other value that is not included in the predefined user properties.

**Bulk mode**

```javascript
var options = {};

options.customValueA = "Custom value A";
options.customValueB = "Custom value B";
// ...

Countly.userDataBulk.setUserProperties(options);

// Unless you call this last function your data would not be sent to your server
Countly.userDataBulk.save();
```

**Singular mode**

```javascript
var options = {};

options.customValueA = "nicola";
options.customValueB = "info@nicola.tesla";
// ...

Countly.setUserData(options);
```

#### Predefined Values

Predefined user properties are a set of default keys that are commonly used in visitor data collection.

Bellow you can see how this can be set using the singular user property access mode and using the bulk mode:

**Bulk mode**

```javascript
var options = {};

options.name = "Name of User";
options.username = "Username";
options.email = "User Email";
options.organization = "User Organization";
options.phone = "User Contact number";
options.picture = "https://count.ly/images/logos/countly-logo.png";
options.picturePath = "";
options.gender = "Male";
options.byear = 1989;

Countly.userDataBulk.setUserProperties(options);

// Unless you call this last function your data would not be sent to your server
Countly.userDataBulk.save();
```

**Singular mode**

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

**Bulk mode**

```javascript
Promise.allSettled([
  Countly.userDataBulk.setProperty("key", "value"),
  Countly.userDataBulk.setProperty("increment", 5),
  Countly.userDataBulk.increment("increment"),
  Countly.userDataBulk.setProperty("incrementBy", 5),
  Countly.userDataBulk.incrementBy("incrementBy", 10),
  Countly.userDataBulk.setProperty("multiply", 5),
  Countly.userDataBulk.multiply("multiply", 20),
  Countly.userDataBulk.setProperty("saveMax", 5),
  Countly.userDataBulk.saveMax("saveMax", 100),
  Countly.userDataBulk.setProperty("saveMin", 5),
  Countly.userDataBulk.saveMin("saveMin", 50),
  Countly.userDataBulk.setOnce("setOnce", 200),
  Countly.userDataBulk.pushUniqueValue("type", "morning"),
  Countly.userDataBulk.pushValue("type", "morning"),
  Countly.userDataBulk.pullValue("type", "morning")
]).then(values => {
  // We need to call the "save" in then block else it will cause a race condition and "save" may call before all the user profiles calls are completed
  Countly.userDataBulk.save();
});
```

**Singular mode**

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
