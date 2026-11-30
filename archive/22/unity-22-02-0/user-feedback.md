---
title: "Unity (22.02.0) > User feedback"
id: 13578391556121
url: https://support.countly.com/hc/en-us/articles/13578391556121-Unity-22-02-0
section: "SDK Archive"
edited_at: 2026-05-19T16:10:27Z
page: ../unity-22-02-0.md
---

## User feedback

### Ratings

Rating is a customer satisfaction tool that collects direct user feedback. For more details, please see the [Rating documentation](https://support.countly.com/hc/en-us/articles/360037641291).

#### Manual rating reporting

When a user rates your application, you can report it to the Countly server.

Example:

```
await countly.StarRating.ReportStarRatingAsync(platform: "android", appVersion: "0.1", rating: 3);
```

All parameters are mandatory.

- **platform -** (string) the name of the platform.
- **appVersion -** (string) the current version of the app.
- **rating -** (int) value from 0 to 5 that will be set as the rating value.

### Consent

If consent is required, recording star rating requires`StarRating`consent. If consent is required and not give, it will not be possible to record star rating.
