---
title: "Flutter > Adding the SDK to the Project"
id: 360037944212
url: https://support.countly.com/hc/en-us/articles/360037944212-Flutter
section: "SDK Specs"
edited_at: 2026-12-02T01:37:51Z
page: ../flutter.md
---

## Adding the SDK to the Project

Add this to your project's `pubspec.yaml` file:

```yaml
dependencies:
  countly_flutter: ^26.8.0
```

After you can install packages from the command line with Flutter:

```bash
flutter pub get
```

### Android Repository

On Android, this SDK uses the Countly Android SDK, which is published in the Countly Maven repository at `https://maven.countly.com`. The SDK adds this repository to your Android build. Add it yourself, next to `google()` and `mavenCentral()`, when:

- your app declares its repositories in `settings.gradle`,
- your app uses the Flutter module as AAR files (`flutter build aar`),
- your build downloads its dependencies through a mirror of Maven Central (add the repository to the mirror).

```java
maven {
  url = 'https://maven.countly.com'
  content { includeGroupByRegex 'ly\\.count\\..*' }
}
```

In `settings.gradle.kts`, use this form:

```java
maven {
  url = uri("https://maven.countly.com")
  content { includeGroupByRegex("ly\\.count\\..*") }
}
```
