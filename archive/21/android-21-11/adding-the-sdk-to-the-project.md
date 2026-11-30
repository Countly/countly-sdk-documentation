---
title: "Android (21.11) > Adding the SDK to the project"
id: 11104063417241
url: https://support.countly.com/hc/en-us/articles/11104063417241-Android-21-11
section: "SDK Archive"
edited_at: 2026-05-19T13:11:38Z
page: ../android-21-11.md
---

## Adding the SDK to the project

You need to use the MavenCentral repository to download the SDK package. If it is not included in your project, include it as follows:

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
    compile 'ly.count.android:sdk:21.11.0'
}
```
