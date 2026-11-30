---
title: "Android (24.1) > Adding the SDK to the Project"
id: 30761919688729
url: https://support.countly.com/hc/en-us/articles/30761919688729-Android-24-1
section: "SDK Archive"
edited_at: 2026-11-03T19:15:40Z
page: ../android-24-1.md
---

## Adding the SDK to the Project

You need to use the MavenCentral repository to download the SDK package. If it is not included in your project, include it, with the following code:

```
buildscript {
  repositories {
      mavenCentral()
  }
}
```

Now, add the Countly SDK dependency (**use the latest SDK version currently available from gradle, not specifically the one shown in the sample below**).

```java
dependencies {
  implementation 'ly.count.android:sdk:24.1.0'
}
```
