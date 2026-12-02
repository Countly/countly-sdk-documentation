---
title: "Android SDK (19.09) > Attribution analytics & install campaigns"
id: 360038978452
url: https://support.countly.com/hc/en-us/articles/360038978452-Android-SDK-19-09
section: "SDK Archive"
edited_at: 2026-12-01T10:10:34Z
page: ../android-sdk-19-09.md
---

## Attribution analytics & install campaigns

[Countly Attribution Analytics](https://count.ly/attribution-analytics) allows you to measure your marketing campaign performance by attributing installs from specific campaigns. This feature is available for Countly Enterprise.

In order to get more precise attribution on Android it is highly recommended to allow Countly to listen to **INSTALL_REFERRER** intent and you can do that by adding following XML code to your **AndroidManifest.xml** file, inside **application** tag.

```xml
<receiver android:name="ly.count.android.sdk.ReferrerReceiver" android:exported="true">
	<intent-filter>
		<action android:name="com.android.vending.INSTALL_REFERRER" />
	</intent-filter>
</receiver>
```

Note that modifying **AndroidManifest.xml** file is the only thing you would need to do, in order to start getting data from your campaigns via Attribution Analytics plugin.

For more information about how to setup your campaigns, please [see this documentation](http://resources.count.ly/docs/referral-analytics).
