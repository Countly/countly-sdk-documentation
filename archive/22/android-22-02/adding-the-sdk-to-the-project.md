---
title: "Android (22.02) > Adding the SDK to the Project"
id: 11104014467737
url: https://support.countly.com/hc/en-us/articles/11104014467737-Android-22-02
section: "SDK Archive"
edited_at: 2026-05-19T13:01:43Z
page: ../android-22-02.md
---

## Adding the SDK to the Project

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
    compile 'ly.count.android:sdk:22.02.3'
}
```
