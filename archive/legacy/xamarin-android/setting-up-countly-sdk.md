---
title: "Xamarin (Android) > Setting up Countly SDK"
id: 360037813691
url: https://support.countly.com/hc/en-us/articles/360037813691-Xamarin-Android
section: "SDK Archive"
edited_at: 2026-05-19T10:46:19Z
page: ../xamarin-android.md
---

## Setting up Countly SDK

First, you'll need to decide which device ID generation strategy to use. There are several options defined below:

First and easiest method is, if you want Countly SDK to take care of device ID seamlessly, use line below. Do not put a trailing "/" at the end of the server URL or it won't work. Starting from the version 16.12.03, the SDK will erase the trailing "/" and write a warning to the log.

```csharp
Countly.SharedInstance().Init(this, "https://YOUR_SERVER", "YOUR_APP_KEY");
```

> [!NOTE]
> **Which server/host should I use inside SDK?**
>
> If you are using Countly Enterprise trial servers use `https://try.count.ly`, `https://us-try.count.ly` or `https://asia-try.count.ly`. Basically the domain you are accessing your trial dashboard from.
>
> If you use Countly Lite and Countly Enterprise, use your own domain name or IP address like [https://example.com](https://example.com) or [https://IP](https://IP) (if SSL is setup).

Second, you can specify device ID by yourself if you have one (it has to be unique per device):

```csharp
Countly.SharedInstance().Init(this, "https://YOUR_SERVER", "YOUR_APP_KEY", "YOUR_DEVICE_ID");
```

Third, you can rely on Google Advertising ID for device ID generation.

```csharp
Countly.SharedInstance().Init(this, "https://YOUR_SERVER", "YOUR_APP_KEY", null, DeviceId.Type.AdvertisingId);
```

Or, you can use OpenUDID:

```csharp
Countly.SharedInstance().Init(this, "https://YOUR_SERVER", "YOUR_APP_KEY", null, DeviceId.Type.OpenUdid);
```

For all of those different approaches, `Countly.SharedInstance().Init(...)` method should be called from your `Application` subclass (preferred), or from your main activity `OnCreate` method.

In the case of OpenUDID you'll need to include the following declaration into your `AndroidManifest.xml`:

```xml
<service android:name="org.openudid.OpenUDID_service">
    <intent-filter>
        <action android:name="org.openudid.GETUDID" />
    </intent-filter>
</service>
```

In the case of Google Advertising ID, please make sure that you have Google Play services 4.0+ included into your project. Also, note that Advertising ID silently falls back to OpenUDID in case it failed to get Advertising ID when Google Play services are not available on a device.

After `Countly.sharedInstance().init(...)` call you'll need to add following calls to all your activities:

- Call `Countly.sharedInstance().onStart()` in onStart.
- Call `Countly.sharedInstance().onStop()` in onStop.

If the "onStart" and "onStop" calls are not added some functionality will not work, for example, sessions will not be tracked. The countly "onStart" has to be called in the activities "onStart" function, it can not be called in "onCreate" or any other place otherwise the application will receive exceptions.

![](https://count.ly/images/guide/a258a5e-Image1.png)

Additionally, make sure that *INTERNET* permission is set if there's none in your manifest file.

### Enabling logging

If logging is enabled then our SDK will print out debug messages about its internal state and encountered problems.

When advice doing this while implementing countly features in your application.

```csharp
Countly.SharedInstance().SetLoggingEnabled(true);
```

**Changing a device ID**

In case your application authenticates users, you can also change device ID to your user ID later. This helps you identify a specific user with a specific ID on a device she logs in, and the same scenario can also be used in cases this user logs in using a different way (e.g tablet, another mobile phone or web). In this case, any data stored in Countly server database and associated with temporary device ID will be transferred into user profile with device id you specified in the following method call:

```csharp
Countly.SharedInstance().ChangeDeviceId("New device ID");
```

Whenever your authenticated user logs out, in case you want to track history and further activity under another Countly user, call:

```csharp
Countly.SharedInstance().ChangeDeviceId(DeviceId.Type.OpenUdid, null);
```

You can also set Advertising ID as your device ID generation strategy or even supply your own string with `DeviceId.Type.DeveloperSupplied` type.

**Retrieving the device id and its type**

You may want to see what device id Countly is assigning for the specific device and what the source of that it is. For that, you may use the following calls. The id type is an enum with the possible values of: "DeveloperSupplied", "OpenUdid", "AdvertisingId".

```csharp
string usedId = Countly.SharedInstance().GetDeviceID();
Type idType = Countly.SharedInstance().GetDeviceIDType();
```

**Forcing HTTP POST**

If the data sent to the server is short enough, the SDK will use HTTP GET requests. In case you want an override so that HTTP POST is used in all cases, set the "HttpPostForced" property after you called "Init". You can use the same function to later in the app's lifecycle disable the override. This function has to be called every time the app starts.

```csharp
//the init call before the override
Countly.SharedInstance().Init(this, "https://YOUR_SERVER", "YOUR_APP_KEY", "YOUR_DEVICE_ID");
  
//enabling the override
Countly.SharedInstance().HttpPostForced = true;
  
//disabling the override
Countly.SharedInstance().HttpPostForced = false;
```

**Parameter Tampering Protection**

You can set optional `salt` to be used for calculating checksum of request data, which will be sent with each request using `&checksum` field. You need to set exactly the same `salt` on Countly server. If `salt` on Countly server is set, all requests would be checked for validity of `&checksum` field before being processed.

```csharp
Countly.SharedInstance().EnableParameterTamperingProtection("salt");
```

#### Using Proguard

Proguard obfuscates OpenUDID and if you use it as for your ID, then Countly can't generate ID anymore, and thus can't send anything. Therefore you need to exclude OpenUDID from being obfuscated with the following one-liner:

```java
-keep class org.openudid.** { *; }
```

**Note:** Make sure you use App Key (found under Management -> Applications) and not API Key. Entering API Key will not work.
