---
title: "Flutter (23.2) > Adding the SDK to the project"
id: 20143743115801
url: https://support.countly.com/hc/en-us/articles/20143743115801-Flutter-23-2
section: "SDK Archive"
edited_at: 2023-06-29T16:26:15Z
page: ../flutter-23-2.md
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
