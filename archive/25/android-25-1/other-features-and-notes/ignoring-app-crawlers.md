---
title: "Android (25.1) > Other Features and Notes > Ignoring App Crawlers"
id: 19627885653276
url: https://support.countly.com/hc/en-us/articles/19627885653276-Android-25-1
section: "SDK Archive"
edited_at: 2026-11-03T19:15:33Z
page: ../../android-25-1.md
---

### Ignoring App Crawlers

Sometimes server data might be polluted with app crawlers which are not real users, and you would like to ignore them. Starting from the 17.05 release, it's possible to ignore app crawlers by filtering on the app level. The current version does that, using device names. Internally, the Countly SDK has a list of crawler device names. If a device name matches one from that list, no information is sent to the server.

At the moment, that list has only one entry: "Calypso AppCrawler". In the future we might add more crawler device names if such are reported. If you have encountered a crawler that is not on that list, and you would like to ignore it, you may add it to your SDK list yourself by calling `addAppCrawlerName`.

Currently, the SDK ignores crawlers by default. If you would like to change this setting, use `ifShouldIgnoreCrawlers`. If you would like to check if the current device was detected as a crawler, use `isDeviceAppCrawler`. Detection is done in the init function, meaning you would have to add the crawler names before that and perform the check after.

```java
CountlyConfig config = new CountlyConfig(this, COUNTLY_APP_KEY, COUNTLY_SERVER_URL);

//set that the sdk should ignore app crawlers
config.setShouldIgnoreAppCrawlers(true);

//set that the sdk should not ignore app crawlers
config.setShouldIgnoreAppCrawlers(false);

//add app crawler device names to ignore
config.setAppCrawlerNames(new String[] { "App Crawler" });

//returns true if this device is detected as a app crawler and false otherwise
Countly.sharedInstance().requestQueue().isDeviceAppCrawler();
```
