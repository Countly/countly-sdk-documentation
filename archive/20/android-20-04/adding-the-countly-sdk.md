---
title: "Android (20.04) > Adding the Countly SDK"
id: 900004313263
url: https://support.countly.com/hc/en-us/articles/900004313263-Android-20-04
section: "SDK Archive"
edited_at: 2026-05-19T13:29:35Z
page: ../android-20-04.md
---

## Adding the Countly SDK

You can use both Android Studio and Eclipse to add the Countly SDK to your project.

**Adding via Android Studio**

You may use the default JCenter repository to download the SDK package. If it is not included in your project, include it as follows:

```
buildscript {
    repositories {
        jcenter()
    }
}
```

You can also add the Bintray Maven repository:

```
buildscript {
    repositories {
        maven {
            url  "http://dl.bintray.com/countly/maven"
        }
    }
}
```

Now, add the Countly SDK dependency (**use the latest SDK version currently available from gradle, not specifically the one shown in the sample below**).

```java
dependencies {
		compile 'ly.count.android:sdk:20.04.2'
}
```

**Adding the SDK via Eclipse**

Eclipse users can download JARs - `sdk.jar` [from Bintray Release](https://bintray.com/beta/#/countly/maven/sdk?tab=overview) files.

Another option for Eclipse users is to use sources instead of jars. To do so, simply create 2 packages and put sources from the [Github repository](http://github.com/Countly/countly-sdk-android) into the corresponding packages.

> [!NOTE]
> **Generate personalized SDK code snippets**
>
> [The Countly Code Generator](http://code.count.ly) may be used to generate SDK custom code snippets easily and quickly. You may provide values for your custom event or user profile or simply start with basic integration. This service will also generate the necessary code for you to use in your favorite IDE (e.g., Android Studio).

| Component | Package name | Path at Github repo |
|---|---|---|
| Countly SDK | ly.count.android.sdk | countly-sdk-android/sdk/src/main/java/ly/count/android/sdk |
| OpenUDID | org.openudid | countly-sdk-android/sdk/src/main/java/org/openudid |
