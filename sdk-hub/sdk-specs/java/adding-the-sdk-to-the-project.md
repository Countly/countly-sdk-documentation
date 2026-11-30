---
title: "Java > Adding the SDK to the Project"
id: 360037813891
url: https://support.countly.com/hc/en-us/articles/360037813891-Java
section: "SDK Specs"
edited_at: 2026-11-30T13:35:26Z
page: ../java.md
---

## Adding the SDK to the Project

The SDK is published to the Countly Maven repository at `https://maven.countly.com`. For Gradle, add the repository once, next to `mavenCentral()`, in the `dependencyResolutionManagement` block of your `settings.gradle` file (or in the `allprojects` block of the root `build.gradle` file in older projects). For Maven, add it to the `repositories` block of your `pom.xml` file:

**settings.gradle**

```java
dependencyResolutionManagement {
  repositories {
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
    mavenCentral()
    maven {
      url = uri("https://maven.countly.com")
      content { includeGroupByRegex("ly\\.count\\..*") }
    }
  }
}
```

**pom.xml**

```xml
<repositories>
  <repository>
    <id>countly</id>
    <url>https://maven.countly.com</url>
    <releases><enabled>true</enabled></releases>
    <snapshots><enabled>false</enabled></snapshots>
  </repository>
</repositories>
```

> [!NOTE]
> Versions up to 26.8.0 remain available on Maven Central, and newer versions are published only to the Countly Maven repository. The files are signed with the same key as before (`FC8DB0DE234A273BA45E562FB8C83A079A5BBD0C`). Keep `mavenCentral()` in your Gradle repositories: the JSON library the SDK uses, JavaFX, and SDK versions up to 26.8.0 come from there. With the `content` filter, Gradle looks up only Countly packages in the Countly Maven repository.

Then add the dependency (**use the latest SDK version currently available, not specifically the one shown in the sample below**):

```java
dependencies {
  implementation "ly.count.sdk:java:26.12.0"
}
```

Or as:

```xml
<dependency>
  <groupId>ly.count.sdk</groupId>
  <artifactId>java</artifactId>
  <version>26.12.0</version>
</dependency>
```

### Adding the JavaFX UI

The `ly.count.sdk:java` artifact contains the whole SDK and does not draw anything. If your application is a JavaFX desktop application and you want the SDK to show [Feedback Widgets](../java.md#feedback-widgets) and [Content](../java.md#content-zone) on screen, also add the separately published `ly.count.sdk:java-ui` artifact, from the same Countly Maven repository. It pulls the core artifact in as a dependency.

The UI artifact has its own version numbers and is released only when it changes, so its version does not follow the version of the core SDK. Use the latest version of each artifact. Each UI version needs a minimum core SDK version (version 26.12.0 of the UI artifact needs core SDK 26.8.0 or newer), so when you also declare `ly.count.sdk:java`, declare that version or a newer one:

```java
dependencies {
  implementation "ly.count.sdk:java:26.12.0"
  implementation "ly.count.sdk:java-ui:26.12.0"
}
```

Or as:

```xml
<dependency>
  <groupId>ly.count.sdk</groupId>
  <artifactId>java</artifactId>
  <version>26.12.0</version>
</dependency>
<dependency>
  <groupId>ly.count.sdk</groupId>
  <artifactId>java-ui</artifactId>
  <version>26.12.0</version>
</dependency>
```

> [!NOTE]
> The core SDK runs on Java 8 and newer. The UI artifact requires Java 17 and JavaFX 20 or newer with the `javafx.controls` and `javafx.web` modules, because it needs JavaFX's public API for a transparent web view. A backend service or a console application never needs it.
