---
title: "Android (23.06) > Adding the SDK to the Project"
id: 23228065459353
url: https://support.countly.com/hc/en-us/articles/23228065459353-Android-23-06
section: "SDK Archive"
edited_at: 2026-05-19T12:57:49Z
page: ../android-23-06.md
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
    compile 'ly.count.android:sdk:23.6.0'
}
```
