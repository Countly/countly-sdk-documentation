---
title: "Flutter (23.6) > Adding the SDK to the project"
id: 22712581413273
url: https://support.countly.com/hc/en-us/articles/22712581413273-Flutter-23-6
section: "SDK Archive"
edited_at: 2023-09-07T08:37:01Z
page: ../flutter-23-6.md
---

## Adding the SDK to the project

Add this to your package's `pubspec.yaml` file:

```yaml
dependencies:
  countly_flutter:
    git: 
      url: https://github.com/Countly/countly-sdk-flutter-bridge.git
      ref: master
```

You can install packages from the command line with Flutter:

```bash
flutter pub get
```
