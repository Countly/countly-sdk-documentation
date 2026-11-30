---
title: "Xamarin (Android) > Attribution analytics & install campaigns"
id: 360037813691
url: https://support.countly.com/hc/en-us/articles/360037813691-Xamarin-Android
section: "SDK Archive"
edited_at: 2026-05-19T10:46:19Z
page: ../xamarin-android.md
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

Note that modifying **AndroidManifest.xml** file is the only thing you would need to change, in order to start getting data from your campaigns via Attribution Analytics plugin.

For more information about how to set up your campaigns, please [see this documentation](http://resources.count.ly/docs/referral-analytics).
