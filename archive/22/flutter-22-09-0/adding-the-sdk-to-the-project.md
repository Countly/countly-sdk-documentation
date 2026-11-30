---
title: "Flutter (22.09.0) > Adding the SDK to the project"
id: 15911643081369
url: https://support.countly.com/hc/en-us/articles/15911643081369-Flutter-22-09-0
section: "SDK Archive"
edited_at: 2026-05-19T16:01:54Z
page: ../flutter-22-09-0.md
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
