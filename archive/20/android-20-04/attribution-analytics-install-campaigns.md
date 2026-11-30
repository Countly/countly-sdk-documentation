---
title: "Android (20.04) > Attribution analytics & install campaigns"
id: 900004313263
url: https://support.countly.com/hc/en-us/articles/900004313263-Android-20-04
section: "SDK Archive"
edited_at: 2026-05-19T13:29:35Z
page: ../android-20-04.md
---

## Attribution analytics & install campaigns

[Countly Attribution Analytics](https://count.ly/attribution-analytics) allows you to measure your marketing campaign performance by attributing installs from specific campaigns. This feature is available for the Enterprise Edition.

We highly recommend allowing Countly to listen to the **INSTALL_REFERRER** intent in order to receive more precise attribution on Android, something you may do by adding the following XML code to your **AndroidManifest.xml** file inside the **application** tag.

```xml
<receiver android:name="ly.count.android.sdk.ReferrerReceiver" android:exported="true">
	<intent-filter>
		<action android:name="com.android.vending.INSTALL_REFERRER" />
	</intent-filter>
</receiver>
```

Note that modifying your **AndroidManifest.xml** file is the only thing you would need to do in order to start receiving data from your campaigns via the Attribution Analytics plugin.

**For more information about how to set up your campaigns, please** [**review this documentation**](http://resources.count.ly/docs/referral-analytics)**.**
