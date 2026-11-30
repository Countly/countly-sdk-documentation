---
title: "Android (25.4) > Adding the SDK to the Project"
id: 25399944852892
url: https://support.countly.com/hc/en-us/articles/25399944852892-Android-25-4
section: "SDK Archive"
edited_at: 2026-11-03T19:15:29Z
page: ../android-25-4.md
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
  implementation 'ly.count.android:sdk:25.4.9'
}
```
