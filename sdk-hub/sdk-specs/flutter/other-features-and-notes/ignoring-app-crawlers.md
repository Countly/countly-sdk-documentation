---
title: "Flutter > Other Features and Notes > Ignoring App Crawlers"
id: 360037944212
url: https://support.countly.com/hc/en-us/articles/360037944212-Flutter
section: "SDK Specs"
edited_at: 2026-12-28T10:31:49Z
page: ../../flutter.md
---

### Ignoring App Crawlers

In Android, the SDK sends no data from app crawlers, which are not real users. It detects them by their device names, and the built-in list has the "Calypso AppCrawler" name. To add more device names to the list:

```java
config.setAppCrawlerNames(["App Crawler"]);
```
