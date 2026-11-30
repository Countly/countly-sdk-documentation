---
title: "iOS, watchOS, tvOS & macOS (25.1) > Other Features and Notes > A/B Testing Variant Information"
id: 19627972441500
url: https://support.countly.com/hc/en-us/articles/19627972441500-iOS-watchOS-tvOS-macOS-25-1
section: "SDK Archive"
edited_at: 2026-11-03T19:15:32Z
page: ../../ios-watchos-tvos-macos-25-1.md
---

### A/B Testing Variant Information

You can access all the A/B test variants for your Countly application within your mobile app. This information can be useful while testing your app with different variants. There are four calls you can use for fetching, accessing, and enrolling for your variants.

#### Fetching Test Variants

You can fetch a map of all A/B testing parameters (keys) and variants associated with it:

**Objective-C**

```objectivec
[Countly.sharedInstance.remoteConfig testingDownloadVariantInformation:^(CLYRequestResult _Nonnull response, NSError *_Nonnull error) {
   // do sth
}];
```

**Swift**

```swift
Countly.sharedInstance().remoteConfig.testingDownloadVariantInformation({ response, error in
   // do something
})
```

You must provide a callback to be called when the fetching process ends. Depending on the situation, this would return a RequestResponse Enum (Success, NetworkIssue, or Error) as the first parameter and a String error as the second parameter if there was an error ("null" otherwise).

#### Accessing Fetched Test Variants

When test variants are fetched, they are stored in memory. As it is not stored persistently if the memory is erased (like in the case of an app restart), you must fetch the variants again. So a common flow is to use the fetched values right after fetching them. To access all fetched values, you can use:

**Objective-C**

```objectivec
NSDictionary*allVariants = [Countly.sharedInstance.remoteConfig testingGetAllVariants];
```

**Swift**

```swift
let allVariants = Countly.sharedInstance().remoteConfig.testingGetAllVariants()
```

This would return a dictionary where a test's parameter is associated with all variants under that parameter. The parameter would be the key, and its value would be a String Array of variants. For example:

```java
{
  "key_1" : ["variant_1", "variant_2"],
  "key_2" : ["variant_3"]
}
```

Or instead you can get the variants of a specific key:

**Objective-C**

```objectivec
NSArray* variants = [Countly.sharedInstance.remoteConfig testingGetVariantsForKey:key];
```

**Swift**

```swift
let variants = Countly.sharedInstance().remoteConfig.testingGetVariants(for: key) as NSArray
```

This would only return a String array of variants for that specific key. If no variants were present for a key, it would return an empty array. A typical result would look like this:

```java
["variant_1", "variant_2"]
```

#### Enrolling For a Variant

After fetching A/B testing parameters and variants from your server, you next would like to enroll the user to a specific variant. To do this, you can use the following method:

**Objective-C**

```objectivec
[Countly.sharedInstance.remoteConfig testingEnrollIntoVariant:key variantName:variantName completionHandler:^(CLYRequestResult _Nonnull response, NSError *_Nonnull error) {
   // do sth
}];
```

**Swift**

```swift
Countly.sharedInstance().remoteConfig.testingEnroll(intoVariant: key, variantName: variantName) { response, error in
   // do sth
}
```

Here the 'valueKey' would be the parameter of your A/B test, and 'variantName' is the variant you have fetched and selected to enroll for. The callback function is mandatory and works the same way as explained above in the Fetching Test Variants section.
