---
title: "Android SDK (19.02) > Adding Countly SDK"
id: 360038842151
url: https://support.countly.com/hc/en-us/articles/360038842151-Android-SDK-19-02
section: "SDK Archive"
edited_at: 2026-05-19T13:49:09Z
page: ../android-sdk-19-02.md
---

## Adding Countly SDK

You can use both Android Studio and Eclipse to add Countly SDK to your project.

**Adding via Android Studio**

To download the SDK package you can use the default JCenter repository. If it's not included in your project, include it like this:

```text
buildscript {
    repositories {
        jcenter()
    }
}
```

You can also add the Bintray Maven repository:

```text
buildscript {
    repositories {
        maven {
            url  "http://dl.bintray.com/countly/maven"
        }
    }
}
```

Now, add Countly SDK dependency (**use latest SDK version from gradle, not the one below**).

```text
dependencies {
		compile 'ly.count.android:sdk:19.02.3'
}
```

**Adding SDK via Eclipse**

Eclipse users can download JARs - `sdk.jar` or `sdk.jar & sdk-messaging.jar` depending on whether you need Countly Push support or not [from Github Releases](https://github.com/Countly/countly-sdk-android/releases) page.

Another option for Eclipse users is to use sources instead of jars. To do that, just create 2 or 3 packages and put sources from [Github repository](http://github.com/Countly/countly-sdk-android) into corresponding packages.

> [!NOTE]
> **Generate personalized SDK code snippets**
>
> [Countly Code Generator](http://code.count.ly) can be used to generate SDK custom code snippets easily and fast. You can provide values for your custom event, or user profile, or just start with basic integration and this service will generate necessary code for you to use in your favorite IDE (e.g Android Studio).

| Component | Package name | Path at Github repo |
|---|---|---|
| Countly SDK | ly.count.android.sdk | countly-sdk-android/sdk/src/main/java/ly/count/android/sdk |
| OpenUDID | org.openudid | countly-sdk-android/sdk/src/main/java/org/openudid |
| Countly Push SDK | ly.count.android.sdk.messaging | countly-sdk-android/sdk/src/main/java/ly/count/android/sdk/messaging |
