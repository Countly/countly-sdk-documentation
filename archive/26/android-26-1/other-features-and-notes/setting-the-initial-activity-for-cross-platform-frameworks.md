---
title: "Android (26.1) > Other Features and Notes > Setting the Initial Activity for Cross-Platform Frameworks"
id: 31949019678108
url: https://support.countly.com/hc/en-us/articles/31949019678108-Android-26-1
section: "SDK Archive"
edited_at: 2026-11-19T10:08:37Z
page: ../../android-26-1.md
---

### Setting the Initial Activity for Cross-Platform Frameworks

The SDK includes a `CountlyInitProvider` ContentProvider that automatically registers activity lifecycle callbacks before `Application.onCreate()` runs. This ensures that the SDK captures the current foreground activity even when initialization happens after the activity has already started. This is a common scenario in cross-platform frameworks such as Flutter and React Native, and in single-activity apps with deferred initialization.

This is handled automatically and requires no additional setup. The provider is declared in the SDK's `AndroidManifest.xml` and is merged into your app via manifest merging.

If you are initializing the SDK from a cross-platform framework wrapper, you can also explicitly provide the current activity during initialization for additional reliability:

```java
CountlyConfig config = new CountlyConfig(context, COUNTLY_APP_KEY, COUNTLY_SERVER_URL);
config.setApplication(activity.getApplication());
config.setInitialActivity(activity);
Countly.sharedInstance().init(config);
```

This ensures that SDK features requiring an activity reference, such as Content overlays and Feedback widgets, can display immediately after initialization without waiting for the next activity lifecycle event.

> [!NOTE]
> For standard native Android apps that initialize from `Application.onCreate()`, calling `setInitialActivity` is not needed. The `CountlyInitProvider` handles initial activity tracking automatically.

> [!WARNING]
> If you need to disable the automatic `CountlyInitProvider`, you can remove it via manifest merger in your app's `AndroidManifest.xml`:
>
> ```xml
> <provider
>     android:name="ly.count.android.sdk.CountlyInitProvider"
>     android:authorities="${applicationId}.countlyInitProvider"
>     tools:node="remove" />
> ```
