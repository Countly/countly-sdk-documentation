---
title: "Android (26.1) > Other Features and Notes > Attribution"
id: 31949019678108
url: https://support.countly.com/hc/en-us/articles/31949019678108-Android-26-1
section: "SDK Archive"
edited_at: 2026-11-19T10:08:37Z
page: ../../android-26-1.md
---

### Attribution

This feature is available for the [Countly Enterprise](https://countly.com/enterprise), but currently server side support for this is limited.

To report install attribution, you would perform the following request:

```java
Countly.sharedInstance().attribution().recordDirectAttribution("countly", "{'cid':'campaign_id', 'cuid':'campaign_user_id'}");
```

For information on how to get these install attribution values, we recommend looking into ["InstallReferrerClient".](https://developer.android.com/reference/com/android/installreferrer/api/InstallReferrerClient)

If you would want to record the advertising ID of the user, you would execute the following code with the retrieved value:

```java
Map<String, String> attributionValues = new HashMap<>();
attributionValues.put(AttributionIndirectKey.AdvertisingID, "valid_advertising_id_value");
Countly.sharedInstance().attribution().recordIndirectAttribution(attributionValues);
```
