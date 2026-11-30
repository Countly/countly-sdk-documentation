---
title: "iOS, watchOS, tvOS & macOS (24.7) > Events"
id: 18155738523292
url: https://support.countly.com/hc/en-us/articles/18155738523292-iOS-watchOS-tvOS-macOS-24-7
section: "SDK Archive"
edited_at: 2026-11-03T19:15:35Z
page: ../ios-watchos-tvos-macos-24-7.md
---

## Events

Here is a quick summary on how to use event recording methods:

### Recording Events

We have recorded an event named **purchase** with different scenarios in the examples below:

- **purchase** event occurred **1** time

**Objective-C**

```objectivec
[Countly.sharedInstance recordEvent:@"purchase"];
```

**Swift**

```swift
Countly.sharedInstance().recordEvent("purchase")
```

- **purchase** event occurred **3** times

**Objective-C**

```objectivec
[Countly.sharedInstance recordEvent:@"purchase" count:3];
```

**Swift**

```swift
Countly.sharedInstance().recordEvent("purchase", count:3)
```

- **purchase** event occurred **1** times with the total amount of **3.33**

**Objective-C**

```objectivec
[Countly.sharedInstance recordEvent:@"purchase" sum:3.33];
```

**Swift**

```swift
Countly.sharedInstance().recordEvent("purchase", sum:3.33)
```

- **purchase** event occurred **3** times with the total amount of **9.99**

**Objective-C**

```objectivec
[Countly.sharedInstance recordEvent:@"purchase" count:3 sum:9.99];
```

**Swift**

```swift
Countly.sharedInstance().recordEvent("purchase", count:3, sum:3.33)
```

- **purchase** event occurred **1** time from **country** : **Germany**, on **app_version** : **1.0**

**Objective-C**

```objectivec
NSDictionary* dict = @{@"country":@"Germany", @"app_version":@"1.0", @"arrayKey": @[@"one", @2, @3.14], @"int": @5, @"bool": @YES, @"double": @3.14, @"intArr": @[@4, @5, @6]};

[Countly.sharedInstance recordEvent:@"purchase" segmentation:dict];
```

**Swift**

```swift
let dict : Dictionary<String, Any> = ["country":"Germany", "app_version":"1.0", "arrayKey": ["one", 2, 3.14], "int": 5, "bool": true, "double": 3.14, "intArr": [4, 5, 6]]

Countly.sharedInstance().recordEvent("purchase", segmentation:dict)
```

- **purchase** event occurred **2** times from **country** : **Germany**, on **app_version** : **1.0**

**Objective-C**

```objectivec
NSDictionary* dict = @{@"country": @"Germany", @"app_version": @"1.0", @"arrayKey": @[@"one", @2, @3.14], @"int": @5, @"bool": @YES, @"double": @3.14, @"intArr": @[@4, @5, @6]};

[Countly.sharedInstance recordEvent:@"purchase" segmentation:dict count:2];
```

**Swift**

```swift
let dict : Dictionary<String, Any> = ["country": "Germany", "app_version": "1.0", "arrayKey": ["one", 2, 3.14], "int": 5, "bool": true, "double": 3.14, "intArr": [4, 5, 6]]

Countly.sharedInstance().recordEvent("purchase", segmentation:dict, count:2)
```

- **purchase** event occurred **2** times with the total amount of **6.66**, from **country**: **Germany**, on **app_version** : **1.0**

**Objective-C**

```objectivec
NSDictionary* dict = @{@"country": @"Germany", @"app_version": @"1.0", @"arrayKey": @[@"one", @2, @3.14], @"int": @5, @"bool": @YES, @"double": @3.14, @"intArr": @[@4, @5, @6]};

[Countly.sharedInstance recordEvent:@"purchase" segmentation:dict count:2 sum:6.66];
```

**Swift**

```swift
let dict : Dictionary<String, Any> = ["country": "Germany", "app_version": "1.0", "arrayKey": ["one", 2, 3.14], "int": 5, "bool": true, "double": 3.14, "intArr": [4, 5, 6]]

Countly.sharedInstance().recordEvent("purchase", segmentation:dict, count:2, sum:6.66)
```

### Timed Events

In the examples below, we recorded a timed event called **level24** to track how long it takes to complete:

- **level24** started

**Objective-C**

```objectivec
[Countly.sharedInstance startEvent:@"level24"];
```

**Swift**

```swift
Countly.sharedInstance().startEvent("level24")
```

- **level24** ended

**Objective-C**

```objectivec
[Countly.sharedInstance endEvent:@"level24"];
```

**Swift**

```swift
Countly.sharedInstance().endEvent("level24")
```

Additionally, you can provide more information, such as the segmentation, count, and sum while ending an event.

- **level24** ended *1* time with the total point of **34578**, from **country** : **Germany**, on **app_version** : **1.0**

**Objective-C**

```objectivec
NSDictionary* dict = @{@"country": @"Germany", @"app_version": @"1.0", @"arrayKey": @[@"one", @2, @3.14], @"int": @5, @"bool": @YES, @"double": @3.14, @"intArr": @[@4, @5, @6]};

[Countly.sharedInstance endEvent:@"level24" segmentation:dict count:1 sum:34578];
```

**Swift**

```swift
let dict : Dictionary<String, Any> = ["country": "Germany", "app_version": "1.0", "arrayKey": ["one", 2, 3.14], "int": 5, "bool": true, "double": 3.14, "intArr": [4, 5, 6]]

Countly.sharedInstance().endEvent("level24", segmentation:dict, count:1, sum:34578)
```

The duration of the event will be calculated automatically when the `endEvent` method is called.

You can also cancel a started timed event using `cancelEvent` method:

Objective-C Swift

Or, if you are measuring the duration of an event yourself, you can record it directly as follows:

- **level24** took 344 seconds to complete:

**Objective-C**

```objectivec
[Countly.sharedInstance recordEvent:@"level24" duration:344];
```

**Swift**

```swift
Countly.sharedInstance().recordEvent("level24", duration:344)
```

Additionally, you can provide more information such as the segmentation, count, and sum.

- **level24** took 344 seconds to complete **2** times with the total point of **34578**, from **country** : **Germany**, on **app_version** : **1.0**

**Objective-C**

```objectivec
NSDictionary* dict = @{@"country": @"Germany", @"app_version": @"1.0", @"arrayKey": @[@"one", @2, @3.14], @"int": @5, @"bool": @YES, @"double": @3.14, @"intArr": @[@4, @5, @6]};

[Countly.sharedInstance recordEvent:@"level24" segmentation:dict count:2 sum:34578 duration:344];
```

**Swift**

```swift
let dict : Dictionary<String, Any> = ["country": "Germany", "app_version": "1.0", "arrayKey": ["one", 2, 3.14], "int": 5, "bool": true, "double": 3.14, "intArr": [4, 5, 6]]

Countly.sharedInstance().recordEvent("level24", segmentation:dict, count:2, sum:34578, duration:344)
```

> [!WARNING]
> **Event Names and Segmentation**
>
> Event names must be non-zero length valid `NSString` and segmentation must be an `NSDictionary` which **does not contain any custom objects**, as it will be converted to JSON.
