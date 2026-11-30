---
title: "Android (26.1) > Adding the SDK to the Project"
id: 31949019678108
url: https://support.countly.com/hc/en-us/articles/31949019678108-Android-26-1
section: "SDK Archive"
edited_at: 2026-11-19T10:08:37Z
page: ../android-26-1.md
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
  implementation 'ly.count.android:sdk:26.1.5'
}
```

> [!NOTE]
> As of 26.1.5, the SDK supports API level 37 and declares a compile floor of API level 34. Your project must therefore build with a `compileSdk` of 34 or higher, otherwise the build fails when it consumes the SDK. The minimum supported Android version is unchanged at 5.0 (API Level 21).
