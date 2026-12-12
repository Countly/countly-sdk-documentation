---
title: "Android > Adding the SDK to the Project"
id: 360037754031
url: https://support.countly.com/hc/en-us/articles/360037754031-Android
section: "SDK Specs"
edited_at: 2026-12-04T09:19:53Z
page: ../android.md
---

## Adding the SDK to the Project

The SDK is published to the Countly Maven repository at `https://maven.countly.com`. Add the repository once, next to `google()` and `mavenCentral()`, in the `dependencyResolutionManagement` block of your `settings.gradle` file (or in the `allprojects` block of the root `build.gradle` file in older projects):

**settings.gradle**

```java
dependencyResolutionManagement {
  repositories {
    google()
    mavenCentral()
    maven {
      url = 'https://maven.countly.com'
      content { includeGroupByRegex 'ly\\.count\\..*' }
    }
  }
}
```

**settings.gradle.kts**

```java
dependencyResolutionManagement {
  repositories {
    google()
    mavenCentral()
    maven {
      url = uri("https://maven.countly.com")
      content { includeGroupByRegex("ly\\.count\\..*") }
    }
  }
}
```

> [!NOTE]
> Versions up to 26.1.6 remain available on Maven Central, and newer versions are published only to the Countly Maven repository. The files are signed with the same key as before (`FC8DB0DE234A273BA45E562FB8C83A079A5BBD0C`). With the `content` filter, Gradle looks up only Countly packages in this repository.

Now, add the Countly SDK dependency (**use the latest SDK version currently available, not specifically the one shown in the sample below**).

```java
dependencies {
  implementation 'ly.count.android:sdk:26.8.1'
}
```

> [!NOTE]
> The SDK supports API levels up to 37. Your project needs a `compileSdk` of 24 or higher, and the minimum supported Android version is 5.0 (API Level 21).
