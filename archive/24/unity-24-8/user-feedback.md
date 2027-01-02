---
title: "Unity (24.8) > User Feedback"
id: 32872509785116
url: https://support.countly.com/hc/en-us/articles/32872509785116-Unity-24-8
section: "SDK Archive"
edited_at: 2026-12-27T20:14:43Z
page: ../unity-24-8.md
---

## User Feedback

### Star Rating Dialog

When a user rates your application, you can report it to the Countly server.

Example:

```csharp
await Countly.Instance.StarRating.ReportStarRatingAsync(platform: "android", appVersion: "0.1", rating: 3);
```

All parameters are mandatory.

- **platform -** (string) the name of the platform.
- **appVersion -** (string) the current version of the app.
- **rating -** (int) value from 0 to 5 that will be set as the rating value.

### Consent

If consent is required, recording Star Rating requires`StarRating`consent. If consent is required and not given, recording a Star Rating will not be possible.
