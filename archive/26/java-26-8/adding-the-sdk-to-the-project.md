---
title: "Java (26.8) > Adding the SDK to the Project"
id: 32219264374812
url: https://support.countly.com/hc/en-us/articles/32219264374812-Java-26-8
section: "SDK Archive"
edited_at: 2026-11-30T13:34:18Z
page: ../java-26-8.md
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
  implementation "ly.count.sdk:java:26.8.0"
}
```

Or as:

```xml
<dependency>
  <groupId>ly.count.sdk</groupId>
  <artifactId>java</artifactId>
  <version>26.8.0</version>
  <type>pom</type>
</dependency>
```

### Adding the JavaFX UI

The `ly.count.sdk:java` artifact contains the whole SDK and does not draw anything. If your application is a JavaFX desktop application and you want the SDK to show [Feedback Widgets](../java-26-8.md#feedback-widgets) and [Content](../java-26-8.md#content-zone) on screen, also add the separately published `ly.count.sdk:java-ui` artifact. It pulls the core artifact in as a dependency.

```java
dependencies {
  implementation "ly.count.sdk:java-ui:26.8.0"
}
```

Or as:

```xml
<dependency>
  <groupId>ly.count.sdk</groupId>
  <artifactId>java-ui</artifactId>
  <version>26.8.0</version>
</dependency>
```

> [!NOTE]
> The core SDK runs on Java 8 and newer. The UI artifact requires Java 17 and JavaFX 20 or newer with the `javafx.controls` and `javafx.web` modules, because it needs JavaFX's public API for a transparent web view. A backend service or a console application never needs it.
