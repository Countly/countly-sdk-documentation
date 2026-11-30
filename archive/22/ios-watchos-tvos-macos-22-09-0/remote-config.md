---
title: "iOS, watchOS, tvOS & macOS (22.09.0) > Remote Config"
id: 15917842316313
url: https://support.countly.com/hc/en-us/articles/15917842316313-iOS-watchOS-tvOS-macOS-22-09-0
section: "SDK Archive"
edited_at: 2023-09-30T15:48:53Z
page: ../ios-watchos-tvos-macos-22-09-0.md
---

## Remote Config

The Remote Config feature allows you to change the behavior and appearance of your applications at any time, without sending an update to the App Store by creating or updating custom key-value pairs on your Countly Server. You can also create conditions to get different values depending on user criteria. For more details, please see the [Remote Config documentation](https://resources.count.ly/docs/remote-config).

### Setting up Remote Config

Here is how you can utilize the Remote Config feature in your iOS apps:

First, you will need to enable the Remote Config feature upon initial configuration:

**Objective-C**

```objectivec
config.enableRemoteConfig = YES;
```

**Swift**

```swift
config.enableRemoteConfig = true
```

The Countly iOS SDK will automatically fetch the Remote Config keys and values from the Countly Server when launched.

You can also set a completion block on the initial configuration object to be informed about the remote config fetching process results, either with success or failure:

**Objective-C**

```objectivec
config.remoteConfigCompletionHandler = ^(NSError * error)
{
    if (!error)
    {
        NSLog(@"Remote Config is ready to use!");
    }
    else
    {
        NSLog(@"There was an error while fetching Remote Config:\n%@", error);
    }
};
```

**Swift**

```swift
config.remoteConfigCompletionHandler =
{ (error : Error?) in
    if (error == nil)
    {
        print("Remote Config is ready to use!")
    }
    else
    {
        print("There was an error while fetching Remote Config:\n\(error!.localizedDescription)")
    }
}
```

Once fetched, you can access the Remote Config values using the `remoteConfigValueForKey` method:

**Objective-C**

```objectivec
id value = [Countly.sharedInstance remoteConfigValueForKey:@"foo"];

if (value) // if value exists, you can use it as you see fit
{
        NSLog(@"Value %@", [value description]);
}
else //if value does not exist, you can set your default fallback value
{
    value = @"Default Value";
}
```

**Swift**

```swift
var value : Any? = Countly.sharedInstance().remoteConfigValue(forKey:"foo")

if (value == nil) //if value does not exist, you can set your default fallback value
{
        value = "default value"
}
else // if value exists, you can use it as you see fit
{
        print("value \(String(describing: value))")
}
```

The Remote Config values are stored locally on the device. This means you can access the latest fetched values even while the Countly Server is not reachable. If the Remote Config was never retrieved from the Countly Server before or after the given key was not defined, this method will return as `nil`, meaning you can fall back to your desired default value.

### Manual Remote Config

You can also trigger the fetching and updating of Remote Config values anytime you would like:

**Objective-C**

```objectivec
[Countly.sharedInstance updateRemoteConfigWithCompletionHandler:^(NSError * error)
{
    if (!error)
    {
        NSLog(@"Remote Config is updated and ready to use!");
    }
    else
    {
        NSLog(@"There is an error while updating Remote Config:\n%@", error);
    }
}];
```

**Swift**

```swift
Countly.sharedInstance().updateRemoteConfig
{ (error : Error?) in
    if (error == nil)
    {
        print("Remote Config is updated and ready to use!")
    }
    else
    {
        print("There was an error while fetching Remote Config:\n\(error!.localizedDescription)")
    }
}
```

### Filtered Value Update

You can also trigger partial updates for the Remote Config values you would like at any time. Adhere to the following in order to only update the values for the keys specified by you:

**Objective-C**

```objectivec
[Countly.sharedInstance updateRemoteConfigOnlyForKeys:@[@"key1", @"key2"] completionHandler:^(NSError * error)
{
    if (!error)
    {
        NSLog(@"Remote Config is updated only for given keys and ready to use!");
    }
    else
    {
        NSLog(@"There is an error while updating Remote Config:\n%@", error);
    }
}];
```

**Swift**

```swift
Countly.sharedInstance().updateRemoteConfigOnly(forKeys:["key1","key2"])
{ (error : Error?) in
    if (error == nil)
    {
        print("Remote Config is updated only for given keys ready to use!")
    }
    else
    {
        print("There was an error while fetching Remote Config:\n\(error!.localizedDescription)")
    }
}
```

To update the values, except for the keys specified by you, adhere to the following:

**Objective-C**

```objectivec
[Countly.sharedInstance updateRemoteConfigExceptForKeys:@[@"key3", @"key4"] completionHandler:^(NSError * error)
{
    if (!error)
    {
        NSLog(@"Remote Config is updated except for given keys and ready to use !");
    }
    else
    {
        NSLog(@"There is an error while updating Remote Config:\n%@", error);
    }
}];
```

**Swift**

```swift
Countly.sharedInstance().updateRemoteConfigExcept(forKeys:["key3","key4"])
{ (error : Error?) in
    if (error == nil)
    {
        print("Remote Config is updated except for given keys ready to use!")
    }
    else
    {
        print("There was an error while fetching Remote Config:\n\(error!.localizedDescription)")
    }
}
```
