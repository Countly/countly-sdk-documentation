---
title: "User Identification and Properties"
id: 21655170200220
url: https://support.countly.com/hc/en-us/articles/21655170200220-User-Identification-and-Properties
section: "Quick Access"
edited_at: 2026-11-30T13:34:26Z
---

# User Identification and Properties

> [!NOTE]
> This integration guide includes selected snippets from the SDK spec documentation. For more detail, always check the spec documentation of your specific SDK.

SDKs' default behavior is to track the device it is running on (with a unique device ID), where each user you see in your dashboard indicates a device (like browser or a phone.) However if you are able identify the person using that device you can let the SDK know and this way migrate from device tracking to user tracking.

Do not forget to check our User Tracking strategy guide:

- [Tracking Users in Countly](https://support.countly.com/hc/en-us/articles/900002449486)

You can also provide user information like a username or email address. This will allow you to distinguish users further on "User Profiles".

> [!NOTE]
> User Profiles is a [Countly Enterprise](https://countly.com/enterprise) plugin and built-in [Flex](https://countly.com/flex).

---

## User Identification

To change the device ID provide your unique identifier.

**For Web:**

**Asynchronous**

```javascript
Countly.q.push(['set_id', "newID"]);
```

**Synchronous**

```javascript
Countly.set_id("newID");
```

**For Android:**

```java
Countly.sharedInstance().deviceId().setID("newID");
```

**For iOS:**

**Objective-C**

```objectivec
[Countly.sharedInstance setID:@"newID"];
```

**Swift**

```swift
Countly.sharedInstance().setID("newID")
```

**For Swift:**

```swift
Countly.shared.deviceID.setID("newID")
```

**For Node:**

```javascript
Countly.set_id("newID");
```

**For Flutter:**

```java
Countly.instance.deviceId.setID("newID");
```

**For Dart:**

```java
final sdk = Countly.defaultInstance!;

// change alias for the same user (merge)
await sdk.id.changeWithMerge("newID");

// for a new user (without merge)
await sdk.id.changeWithoutMerge("newAnonymousID");
await sdk.consents.giveConsent();
```

**For HarmonyOS:**

```typescript
await Countly.sharedInstance().deviceId.setID('newID');
```

**For React Native:**

```javascript
Countly.deviceId.setID("newID");

// or explicitly control merge behavior
Countly.deviceId.changeID("newID", true);
Countly.deviceId.changeID("newAnonymousID", false);
```

**For Windows:**

```csharp
await Countly.Instance.SetId("newID");
```

**For Unity:**

```csharp
Countly.Instance.Device.SetId("newID");
```

**For Java:**

```java
Countly.instance().deviceId().setID("newID");
```

**For C++:**

To create a new user you would call:

```cpp
cly::Countly::getInstance().setDeviceID("newID", false);
```

To change the server alias (device ID) of the **same** user you would use:

```cpp
cly::Countly::getInstance().setDeviceID("newID", true);
```

**For API Call:**

Simply providing a device ID in your requests will create a user if they don't exist in your server yet. Whenever you want to change the device ID of an already existing user (basically the alias they have in the server) then you can do it the following way:

PS: This is a **resource intensive** operation for server which we call 'user merging' so use it sparingly.

```bash
curl --request GET \
  --url 'https://YOUR_SERVER/i?app_key=APP_KEY&device_id=NEW_DEVICE_ID&old_device_id=PREVIOUS_DEVICE_ID' \
  --header 'Accept: application/json' \
  --header 'Content-Type: application/json' \
```

You should expect the response to be:

```bash
# 200
{
  "result": "Success"
}
```

**For Web, Android, iOS, Swift, Node, Flutter, Dart, HarmonyOS, React Native, Windows, Unity, Java, C++:**

If you want to learn more about the feature integration and settings, have a look at the SDK documentation below:

**For Web:**

- [Device ID Management](https://support.countly.com/hc/en-us/articles/360037441932#h_01HABTQ438A1RWJXN4K84XP16R)

**For Android:**

- [Device ID Management](https://support.countly.com/hc/en-us/articles/360037754031#h_01HAVQDM5TMQ1QR8F433J3B5P3)

**For iOS:**

- [Device ID Management](https://support.countly.com/hc/en-us/articles/360037753511#h_01HAVHW0RPRWDT82DVYT4ABT9V)

**For Swift:**

- [Device ID Management](https://support.countly.com/hc/en-us/articles/31734326636572#h_01M74QBNEP9BHP68NFNVFZNXS0)

**For Node:**

- [Device ID Management](https://support.countly.com/hc/en-us/articles/360037442892#h_01HABTSEDGC162BVG9Y5PZY0YE)

**For Flutter:**

- [Device ID Management](https://support.countly.com/hc/en-us/articles/360037944212#h_01H930GAQ65W1S9T2R1K2EQQFJ)

**For Dart:**

- [Device ID Management](https://support.countly.com/hc/en-us/articles/25623697635356#h_01H930GAQ65W1S9T2R1K2EQQFJ)

**For HarmonyOS:**

- [Device ID Management](https://support.countly.com/hc/en-us/articles/27089854037276#h_01HND_DEVICEID)

**For React Native:**

- [Device ID Management](https://support.countly.com/hc/en-us/articles/360037813231#h_01HAVQNJQR4M6EJ5WS9HRBX2Q4)

**For Windows:**

- [Device ID Management](https://support.countly.com/hc/en-us/articles/360037754691#h_01HABTXQF9BT70PJB4WDD4DEA8)

**For Unity:**

- [Device ID Management](https://support.countly.com/hc/en-us/articles/360037813851#h_01HABTZ315QACRZ219TTBZS5ZN)

**For Java:**

- [Device ID Management](https://support.countly.com/hc/en-us/articles/360037813891#h_01HABV0K6CCY07B2BS5JVW72QQ)

**For C++:**

- [Device ID Management](https://support.countly.com/hc/en-us/articles/4416163384857#h_01HABV267V29T7XAKPEGF4Z9RX)

## User Properties

To record predefined (which has a special UI location in your server) or custom User Properties alike:

To understand how you can leverage User Profiles in your dashboard, check the guide below:

- [User Properties and Notes](https://support.countly.com/hc/en-us/articles/4403281285913#h_01HBPA9VW7STYZBQE3BD3T3EKB)

**For Web:**

**Asynchronous**

```javascript
Countly.q.push(['user_details',{
  "name": "John Smith",
  "username": "johnS",
  "email": "js@mail.com",
  "organization": "Company A",
  "phone": "+999000555",
  "picture": "https://imagehost/avatar.jpg", 
  "gender": "M",
  "byear": 1960,
  "custom":{
    "custom key":"custom value",
    ...
  }
}]);
```

**Synchronous**

```javascript
Countly.user_details({
  "name": "John Smith",
  "username": "johnS",
  "email": "js@mail.com",
  "organization": "Company A",
  "phone": "+999000555",
  "picture": "https://imagehost/avatar.jpg",
  "gender": "M",
  "byear": 1960,
  "custom":{
    "custom key":"custom value",
    ...
  }
 });
```

**For Android:**

```java
Map<String, Object> userInformation = new HashMap<>();
userInformation.put("name", "John Smith");
userInformation.put("username", "johnS");
userInformation.put("email", "js@mail.com");
userInformation.put("organization", "Company A");
userInformation.put("phone", "+999000555");
userInformation.put("picture", "https://imagehost/avatar.jpg");
userInformation.put("gender", "M");
userInformation.put("byear", 1960);
userInformation.put("custom key", "custom val");

Countly.sharedInstance().userProfile().setProperties(userInformation);
```

**For iOS:**

**Objective-C**

```objectivec
//default properties
Countly.user.name = @"John Smith";
Countly.user.username = @"johnS";
Countly.user.email = @"js@mail.com";
Countly.user.birthYear = @1960;
Countly.user.organization = @"Company A";
Countly.user.gender = @"M";
Countly.user.phone = @"+999000555";
Countly.user.custom = @{@"custom key": @"custom value"};
Countly.user.pictureURL = @"https://imagehost/avatar.jpg";
//or local image on the device
Countly.user.pictureLocalPath = localImagePath;
```

**Swift**

```swift
//default properties
Countly.user().name = "John Smith" as CountlyUserDetailsNullableString
Countly.user().username = "johnS" as CountlyUserDetailsNullableString
Countly.user().email = "js@mail.com" as CountlyUserDetailsNullableString
Countly.user().birthYear = 1960 as CountlyUserDetailsNullableNumber
Countly.user().organization = "Company A" as CountlyUserDetailsNullableString
Countly.user().gender = "M" as CountlyUserDetailsNullableString
Countly.user().phone = "+999000555" as CountlyUserDetailsNullableString
Countly.user().custom = ["custom key": "custom value"] as CountlyUserDetailsNullableDictionary
Countly.user().pictureURL = "https://imagehost/avatar.jpg" as CountlyUserDetailsNullableString
//or local image on the device
Countly.user().pictureLocalPath = localImagePath as CountlyUserDetailsNullableString
```

**For Swift:**

```swift
// default properties
Countly.shared.userProfile.setProperties([
    "name": "John Smith",
    "username": "johnS",
    "email": "js@mail.com",
    "byear": 1960,
    "organization": "Company A",
    "gender": "M",
    "phone": "+999000555",
    "picture": "https://imagehost/avatar.jpg"
])

// custom properties
Countly.shared.userProfile.setProperty("custom key", value: "custom value")

// or a local image on the device, on iOS and visionOS
Countly.shared.userProfile.setProperty("picturePath", value: "/path/to/avatar.jpg")

Countly.shared.userProfile.save()
```

**For Node:**

```javascript
Countly.user_details({
  "name": "John Smith",
  "username": "johnS",
  "email": "js@mail.com",
  "organization": "Countly",
  "phone": "+999000555",
  "picture": "https://imagehost/avatar.jpg", 
  "gender": "M",
  "byear": 1960,
  "custom":{
    "custom key":"custom value",
    ...
  }
 });
```

**For Flutter:**

```java
Map<String, Object> userProperties= {
  "name": "John Smith",
  "username": "johnS",
  "email": "js@mail.com",
  "organization": "Company A",
  "phone": "+999000555",
  "picture": "https://imagehost/avatar.jpg",
  "gender": "M",
  "byear": "1960",
  "custom key": "custom value"
};
Countly.instance.userProfile.setUserProperties(userProperties);
```

**For Dart:**

```java
final sdk = Countly.defaultInstance!;

await sdk.users.setProperties({
    NamedUserProperty.name: 'John Smith',
    NamedUserProperty.username: 'johnS',
    NamedUserProperty.email: 'js@mail.com',
    NamedUserProperty.organization: 'Company A',
    NamedUserProperty.phone: '+999000555',
    NamedUserProperty.picture: 'https://imagehost/avatar.jpg',
    NamedUserProperty.gender: 'M',
    NamedUserProperty.byear: 1960,
    'custom key': 'custom value',
});
```

**For HarmonyOS:**

```typescript
const userProfile = Countly.sharedInstance().userProfile;

userProfile.setProperties({
  'name': 'John Smith',
  'username': 'johnS',
  'email': 'js@mail.com',
  'organization': 'Company A',
  'phone': '+999000555',
  'picture': 'https://imagehost/avatar.jpg',
  'gender': 'M',
  'byear': 1960,
  'custom key': 'custom value',
});

// property modifiers (also need .save() to flush)
userProfile.increment('launches');
userProfile.incrementBy('points', 50);
userProfile.saveMax('highScore', 100);
userProfile.push('badges', 'gold');

// flush the buffered changes to the server
await userProfile.save();
```

**For React Native:**

```javascript
const options = {};

options.name = "John Smith";
options.username = "johnS";
options.email = "js@mail.com";
options.organization = "Company A";
options.phone = "+999000555";
options.gender = "M";
options.byear = 1960;
  options.custom = {"custom key": "custom value"};
options.picture = "https://imagehost/avatar.jpg";
// or
options.picturePath = "/some/path";
  
Countly.setUserData(options);
```

**For Windows:**

Each time you change a property value, Countly syncs it with a server. If you set value as `null`, you will delete the property.

Example:

```csharp
Countly.UserDetails.Name = "John Smith";
Countly.UserDetails.Username = "johnS";
Countly.UserDetails.Email = "js@mail.com";
Countly.UserDetails.Organization = "Company A";
Countly.UserDetails.Phone = "+999000555";
Countly.UserDetails.Gender = "M";
Countly.UserDetails.BirthYear = 1960;
Countly.UserDetails.Custom.Add("custom key", "custom value");
Countly.UserDetails.Picture = "https://imagehost/avatar.jpg";
// or
Countly.UserDetails.UploadUserPicture(picture_stream);
```

**For Unity:**

```csharp
var userProperties = new Dictionary<string, object="object">
{
  { "name", "John Smith" },
  { "username", "johnS" },
  { "email", "js@mail.com" },
  { "organization", "Company A" },
  { "phone", "+999000555" },
  { "picture", "https://imagehost/avatar.jpg" },
  { "gender", "M" },
  { "byear", 1960 },
  { "custom key", "custom val" },
};
Countly.Instance.UserProfile.SetProperties(userProperties);</string,>
```

**For Java:**

```java
Countly.instance().userProfile().setProperty(PredefinedUserPropertyKeys.NAME, "John Smith");
Countly.instance().userProfile().setProperty(PredefinedUserPropertyKeys.EMAIL, "js@mail.com");
Countly.instance().userProfile().setProperty(PredefinedUserPropertyKeys.USERNAME, "johnS");
Countly.instance().userProfile().setProperty(PredefinedUserPropertyKeys.ORGANIZATION, "Company A");
Countly.instance().userProfile().setProperty(PredefinedUserPropertyKeys.PHONE, "+999000555");
Countly.instance().userProfile().setProperty(PredefinedUserPropertyKeys.PICTURE_PATH, "https://imagehost/avatar.jpg");
Countly.instance().userProfile().setProperty(PredefinedUserPropertyKeys.GENDER, "M");
Countly.instance().userProfile().setProperty(PredefinedUserPropertyKeys.BIRTH_YEAR, 1960);
Countly.instance().userProfile().setProperty("custom key", "custom val");
Countly.instance().userProfile().save();
```

**For C++:**

```
std::map<std::string, std::string> userdetail = { 
  {"name", "John Smith"}, 
  {"username", "johnS"},
  {"email", "js@mail.com"},
  {"phone", "+999000555"},
  {"picture", "https://imagehost/avatar.jpg"},
  {"gender", "M"},
  {"byear", "1960"},
  {"organization", "Company A"},
};
cly::Countly.getInstance().setUserDetails(userdetail);
```

**For API Call:**

You can simply make a POST request to send the user properties:

```bash
curl --request POST \
  --url 'https://YOUR_SERVER/i?app_key=APP_KEY&device_id=DEVICE_ID' \
  --header 'Accept: application/json' \
  --header 'Content-Type: application/json' \
  --data '{
    "user_details": {
      "name": "John Smith",
      "username": "johnS",
      "email": "js@mail.com",
      "organization": "Company A",
      "phone": "+999000555",
      "picture": "https://imagehost/avatar.jpg",
      "gender": "M",
      "byear": 1960,
      "custom": {
        "key": "value",
      }
    }
  }'
```

You should expect the response to be:

```bash
# 200
{
  "result": "Success"
}
```

> [!WARNING]
> If a parameter is set as an empty string, it will be deleted on the server side.

The keys for **predefined user properties** are as follows:

| Key | Type | Description |
|---|---|---|
| name | String | User's full name |
| username | String | User's nickname |
| email | String | User's email address |
| organization | String | User's organization name |
| phone | String | User's phone number |
| picture | String | URL to avatar or profile picture of the user* |
| gender | String | User's gender as M for male and F for female |
| byear | int | User's year of birth as integer |

* With Android and Unity SDKs picturePath and with iOS SDK pictureURL and pictureLocalPath available.

**For Web, Android, iOS, Swift, Node, Flutter, Dart, HarmonyOS, React Native, Windows, Unity, Java, C++:**

If you want to learn more about the feature integration and settings, have a look at the SDK documentation below:

**For Web:**

- [User Profiles](https://support.countly.com/hc/en-us/articles/360037441932#h_01HABTQ439MH1SD5Q76905BRWP)

**For Android:**

- [User Profiles](https://support.countly.com/hc/en-us/articles/360037754031#h_01HAVQDM5V9WJ0K26PAYZF71R3)

**For iOS:**

- [User Profiles](https://support.countly.com/hc/en-us/articles/360037753511#h_01HAVHW0RRRH4M1Y4CDJSHGERJ)

**For Swift:**

- [User Profiles](https://support.countly.com/hc/en-us/articles/31734326636572#h_01M74QBNFTP3Y1E2R4HW78TTBJ)

**For Node:**

- [User Profiles](https://support.countly.com/hc/en-us/articles/360037442892#h_01HABTSEDG0TDK1PCNWM8QENG0)

**For Flutter:**

- [User Profiles](https://support.countly.com/hc/en-us/articles/360037944212#h_01H930GAQ7DZQB56330E1PGK1E)

**For Dart:**

- [User Profiles](https://support.countly.com/hc/en-us/articles/25623697635356#h_01H930GAQ7DZQB56330E1PGK1E)

**For HarmonyOS:**

- [User Profiles](https://support.countly.com/hc/en-us/articles/27089854037276#h_01HND_USERPROFILES)

**For React Native:**

- [User Profiles](https://support.countly.com/hc/en-us/articles/360037813231#h_01HAVQNJQSW54CC0XFHA30BPC8)

**For Windows:**

- [User Profiles](https://support.countly.com/hc/en-us/articles/360037754691#h_01HABTXQF9JJKC5F91FNMKHNT5)

**For Unity:**

- [User Profiles](https://support.countly.com/hc/en-us/articles/360037813851#h_01HABTZ3164RBD3AC31PH330W9)

**For Java:**

- [User Profiles](https://support.countly.com/hc/en-us/articles/360037813891#h_01HABV0K6C4TX8B97XNK8XWNVA)

**For C++:**

- [User Profiles](https://support.countly.com/hc/en-us/articles/4416163384857#h_01HABV267VBEGTN641MTTCYTP2)
