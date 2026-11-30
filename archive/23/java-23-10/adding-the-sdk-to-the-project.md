---
title: "Java (23.10) > Adding the SDK to the Project"
id: 28213661170073
url: https://support.countly.com/hc/en-us/articles/28213661170073-Java-23-10
section: "SDK Archive"
edited_at: 2026-11-03T19:15:41Z
page: ../java-23-10.md
---

## Adding the SDK to the Project

SDK is hosted on MavenCentral, more info can be found [here](https://search.maven.org/artifact/ly.count.sdk/java) and [here](https://search.maven.org/artifact/ly.count.sdk/core). To add it, you first have to add the MavenCentral repository. For Gradle you would do it something like this:

```
buildscript {
  repositories {
    mavenCentral()
  }
}
```

The dependency can be added as:

```
dependencies {
  implementation "ly.count.sdk:java:23.10.0"
}
```

Or as:

```xml
<dependency>
  <groupId>ly.count.sdk</groupId>
  <artifactId>java</artifactId>
  <version>23.10.0</version>
  <type>pom</type>
</dependency>
```
