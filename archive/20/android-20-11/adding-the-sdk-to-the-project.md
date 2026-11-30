---
title: "Android (20.11) > Adding the SDK to the project"
id: 4409196247065
url: https://support.countly.com/hc/en-us/articles/4409196247065-Android-20-11
section: "SDK Archive"
edited_at: 2026-05-19T13:17:05Z
page: ../android-20-11.md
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
    compile 'ly.count.android:sdk:20.11.12'
}
```
