---
title: "Flutter > Other Features and Notes > Flavors"
id: 360037944212
url: https://support.countly.com/hc/en-us/articles/360037944212-Flutter
section: "SDK Specs"
edited_at: 2026-12-02T01:37:51Z
page: ../../flutter.md
---

### Flavors

#### Flutter No Push

Flutter SDK also comes with a flavor without push notification dependencies and uses same methods as the main SDK. The no-push variant of the SDK can be reached from pub dev [here](https://pub.dev/packages/countly_flutter_np).

#### Flutter Lite

Flutter SDK uses Android and iOS SDKs underneath, however it has a lite version which uses Dart SDK instead and comes with minimal overhead and stability. You can reach Flutter Lite and its documentation from [here](https://pub.dev/packages/countly_flutter_lite).

##### Migrating from the Flutter SDK to Flutter Lite

If you are migrating from the Flutter bridge SDK (`countly_flutter`), here are the key differences:

- **Package name**: Changed from `countly_flutter` to `countly_sdk_flutter_lite`.
- **Import**: Changed from `import 'package:countly_flutter/countly_flutter.dart'` to `import 'package:countly_sdk_flutter_lite/countly_sdk_flutter_lite.dart'`.
- **Initialization**: Uses `Countly.init(config)` instead of `Countly.initWithConfig(config)`.
- **Instance access**: Uses `Countly.defaultInstance` instead of `Countly.instance`.
- **Config**: Uses named parameters instead of chained method calls.
- **Consent**: All-or-nothing consent instead of feature-specific consent.
- **Events**: Uses named parameters (`key:`, `count:`, etc.) instead of positional parameters.
- **Views**: Only `startAutoStoppedView` is available. Manual view management (startView, stopViewWithName, etc.) is not available.
- **Device ID**: Uses `id.changeWithMerge()` and `id.changeWithoutMerge()` instead of `deviceId.setID()`.
- **User profiles**: Uses `users.setProperties()` instead of `userProfile.setUserProperties()`.
- **HTTP**: Always uses POST requests (no GET option).
- **Multi-instance**: Supports running multiple SDK instances simultaneously.

The SDK will attempt to migrate data from the Flutter SDK automatically. If you want to skip this migration, set `disableOldDataMigration: true` in the config.
