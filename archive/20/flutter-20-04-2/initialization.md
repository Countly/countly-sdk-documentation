---
title: "Flutter (20.04.2) > Initialization"
id: 900005264923
url: https://support.countly.com/hc/en-us/articles/900005264923-Flutter-20-04-2
section: "SDK Archive"
edited_at: 2026-05-19T16:04:48Z
page: ../flutter-20-04-2.md
---

## Initialization

The shortest way to initiate the SDK if you want Countly SDK to take care of device ID seamlessly, use the code below. You can find your app key on your Countly dashboard, under the "Applications" menu item.

```
// use your server name below if required.
Countly.isInitialized().then((bool isInitialized){
  if(!isInitialized){
      // Features which is required before init should be call here
    Countly.init("https://try.count.ly", APP_KEY).then((value){
      //Features dependent on init should be set here, for e.g Push notifications and consent.
    });
  }else{
    print("Countly: Already initialized.");
  }
});
```
