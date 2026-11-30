---
title: "Android (22.06) > Adding the SDK to the Project"
id: 15806696414745
url: https://support.countly.com/hc/en-us/articles/15806696414745-Android-22-06
section: "SDK Archive"
edited_at: 2026-07-01T20:27:54Z
page: ../android-22-06.md
---

## Adding the SDK to the Project

You need to use the MavenCentral repository to download the SDK package. If it is not included in your project, include it, with the following code:

```java
buildscript {
    repositories {
        mavenCentral()
    }
}
```

Now, add the Countly SDK dependency (**use the latest SDK version currently available from gradle, not specifically the one shown in the sample below**).

```java
dependencies {
    compile 'ly.count.android:sdk:22.06.0'
}
```
