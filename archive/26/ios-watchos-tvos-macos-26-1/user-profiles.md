---
title: "iOS, watchOS, tvOS & macOS (26.1) > User Profiles"
id: 31218713837468
url: https://support.countly.com/hc/en-us/articles/31218713837468-iOS-watchOS-tvOS-macOS-26-1
section: "SDK Archive"
edited_at: 2026-11-03T19:15:23Z
page: ../ios-watchos-tvos-macos-26-1.md
---

## User Profiles

> [!NOTE]
> **Enterprise Edition Feature**
>
> This feature is only available with an [Enterprise Edition](https://countly.com/enterprise) and built-in [Flex](https://countly.com/flex).

You can see detailed user information under the User Profiles section of the Countly Dashboard by recording user properties.

Note: If a property is set as an empty string, it will be deleted from the user on the server side.

### Default User Properties

You can record user properties through the `Countly.sharedInstance.userProfile` accessor, using `setProperty:value:` for a single property or `setProperties:` for several at once. Predefined keys (`name`, `username`, `email`, `organization`, `phone`, `gender`, `picture`, `picturePath`, `byear`) are routed to the matching profile fields, and any other key is stored as a custom user property. Call `save` to send the changes to the Countly Server.

**Objective-C**

```objectivec
CountlyUserDetails *userProfile = Countly.sharedInstance.userProfile;

//set a single property
[userProfile setProperty:@"name" value:@"John Doe"];

//set multiple predefined and custom properties at once
[userProfile setProperties:@{
    @"name": @"John Doe",
    @"username": @"johndoe",
    @"email": @"john@doe.com",
    @"byear": @1970,
    @"organization": @"United Nations",
    @"gender": @"M",
    @"phone": @"+0123456789",
    @"picture": @"https://example.com/pictures/john.jpg", //publicly accessible URL, or use "picturePath" for a local image
    @"customKey": @"customValue"                          //custom property
}];

//pass an empty string to clear a predefined field on the server
[userProfile setProperty:@"phone" value:@""];

//save
[userProfile save];
```

**Swift**

```swift
let userProfile = Countly.sharedInstance().userProfile()

//set a single property
userProfile.setProperty("name", value: "John Doe")

//set multiple predefined and custom properties at once
userProfile.setProperties([
    "name": "John Doe",
    "username": "johndoe",
    "email": "john@doe.com",
    "byear": 1970,
    "organization": "United Nations",
    "gender": "M",
    "phone": "+0123456789",
    "picture": "https://example.com/pictures/john.jpg", //publicly accessible URL, or use "picturePath" for a local image
    "customKey": "customValue"                          //custom property
])

//pass an empty string to clear a predefined field on the server
userProfile.setProperty("phone", value: "")

//save
userProfile.save()
```

You can also discard all pending, unsaved changes with `clear`, and check whether there are queued changes still awaiting a `save` with `hasUnsyncedChanges`.

> [!WARNING]
> **Deprecated Methods**
>
> The following ways of setting user properties are deprecated in favor of `setProperty:value:` and `setProperties:` on `Countly.sharedInstance.userProfile`:
>
> - The direct property setters: `name`, `username`, `email`, `organization`, `phone`, `gender`, `pictureURL`, `pictureLocalPath`, `birthYear`, and `custom`.
> - The `set:value:`, `set:numberValue:`, and `set:boolValue:` modifiers.
> - The `unSet:` modifier. Pass an empty string `@""` to `setProperty:value:` to clear a property instead.
> - The `Countly.user` accessor. Use `Countly.sharedInstance.userProfile` instead.

**Note:** Local images specified on the `picturePath` property will not be persisted exclusively. If a request fails and is retried later, the local image is expected to still be present on the exact same path. Otherwise, the upload will be aborted.

### Custom User Properties

You can record custom user detail properties by adhering to the following:

**Objective-C**

```objectivec
//custom properties
[Countly.sharedInstance.userProfile setProperties:@{@"testkey1": @"testvalue1", @"testkey2": @"testvalue2"}];

//save
[Countly.sharedInstance.userProfile save];
```

**Swift**

```swift
//custom properties
Countly.sharedInstance().userProfile().setProperties(["testkey1": "testvalue1", "testkey2": "testvalue2"])

//save
Countly.sharedInstance().userProfile().save()
```

### Custom User Property Modifiers

Also, you can use custom user property modifiers, such as the following:

**Objective-C**

```objectivec
CountlyUserDetails *userProfile = Countly.sharedInstance.userProfile;

[userProfile setProperty:@"key101" value:@"value101"];
[userProfile setOnce:@"key101" value:@"value101"];
[userProfile setProperty:@"key101" value:@""]; //clear the property on the server

[userProfile increment:@"key102"];
[userProfile incrementBy:@"key102" value:5];
[userProfile multiply:@"key102" value:2];

[userProfile max:@"key102" value:30];
[userProfile min:@"key102" value:20];

[userProfile push:@"key103" value:@"singlevalue"];
[userProfile push:@"key103" values:@[@"a",@"b",@"c",@"d"]];
[userProfile pull:@"key103" value:@"b"];
[userProfile pull:@"key103" values:@[@"a",@"d"]];

[userProfile pushUnique:@"key104" value:@"uniqueValue"];
[userProfile pushUnique:@"key104" values:@[@"uniqueValue2",@"uniqueValue3"]];

//save
[userProfile save];
```

**Swift**

```swift
let userProfile = Countly.sharedInstance().userProfile()

userProfile.setProperty("key101", value:"value101")
userProfile.setOnce("key101", value:"value101")
userProfile.setProperty("key101", value:"") //clear the property on the server

userProfile.increment("key102")
userProfile.increment(by:"key102", value:5)
userProfile.multiply("key102", value:2)

userProfile.max("key102", value:30)
userProfile.min("key102", value:20)

userProfile.push("key103", value:"singlevalue")
userProfile.push("key103", values:["a","b","c","d"])
userProfile.pull("key103", value:"b")
userProfile.pull("key103", values:["a","d"])

userProfile.pushUnique("key104", value:"uniqueValue")
userProfile.pushUnique("key104", values:["uniqueValue2","uniqueValue3"])

//save
userProfile.save()
```

**Note:**Once saved, all properties on `Countly.sharedInstance.userProfile` will be cleared.

### Providing Initial User Properties

You can supply an initial set of user properties on the `CountlyConfig` object before starting the SDK. The properties in `providedUserProperties` are applied and saved automatically right after `start`, which is equivalent to calling `setProperties:` followed by `save` once the SDK has started. Predefined keys are routed to the matching profile fields, and any other key is stored as a custom user property.

**Objective-C**

```objectivec
config.providedUserProperties = @{
    @"name": @"John Doe",
    @"email": @"john@doe.com",
    @"customKey": @"customValue"
};
```

**Swift**

```swift
config.providedUserProperties = [
    "name": "John Doe",
    "email": "john@doe.com",
    "customKey": "customValue"
]
```

### Orientation Tracking

You can set the `enableOrientationTracking` flag on the`CountlyConfig` object before starting Countly. This flag is used for enabling automatic user interface orientation tracking. If set, user interface orientation tracking feature will be enabled and an event will be sent whenever user interface orientation changes. Orientation event will not be sent if consent for `CLYConsentUserDetails` is not given while `requiresConsent` flag is set on initial configuration. Automatic user interface orientation tracking is enabled by default. For disabling it, please set this flag to `NO.`

**Objective-C**

```objectivec
config.enableOrientationTracking = YES;
```

**Swift**

```swift
config.enableOrientationTracking = true
```
