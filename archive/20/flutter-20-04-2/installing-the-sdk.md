---
title: "Flutter (20.04.2) > Installing the SDK"
id: 900005264923
url: https://support.countly.com/hc/en-us/articles/900005264923-Flutter-20-04-2
section: "SDK Archive"
edited_at: 2026-05-19T16:04:48Z
page: ../flutter-20-04-2.md
---

## Installing the SDK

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
