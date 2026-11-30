---
title: "Java (24.1) > Adding the SDK to the Project"
id: 30154812116508
url: https://support.countly.com/hc/en-us/articles/30154812116508-Java-24-1
section: "SDK Archive"
edited_at: 2026-11-03T19:15:25Z
page: ../java-24-1.md
---

## Adding the SDK to the Project

SDK is hosted on MavenCentral, more info can be found [here](https://search.maven.org/artifact/ly.count.sdk/java) and [here](https://search.maven.org/artifact/ly.count.sdk/core). To add it, you first have to add the MavenCentral repository. For Gradle you would do it something like this:

```java
buildscript {
  repositories {
    mavenCentral()
  }
}
```

The dependency can be added as:

```java
dependencies {
  implementation "ly.count.sdk:java:24.1.5"
}
```

Or as:

```xml
<dependency>
  <groupId>ly.count.sdk</groupId>
  <artifactId>java</artifactId>
  <version>24.1.5</version>
  <type>pom</type>
</dependency>
```
