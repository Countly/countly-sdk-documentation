---
title: "Android (25.1) > Other Features and Notes > Attribution"
id: 19627885653276
url: https://support.countly.com/hc/en-us/articles/19627885653276-Android-25-1
section: "SDK Archive"
edited_at: 2026-11-03T19:15:33Z
page: ../../android-25-1.md
---

### Attribution

This feature is available for the [Countly Enterprise](https://countly.com/enterprise), but currently server side support for this is limited.

**To report install attribution, you would perform the following request:**

```
Countly.sharedInstance().attribution().recordDirectAttribution("countly", "{'cid':'campaign_id', 'cuid':'campaign_user_id'}");
```

**In the place of "campaign_id" you would put your retrieved campaign ID value, and in place of "campaign_user_id" you would put your campaign user ID.**

**For information on how to get these install attribution values, we recommend looking into ["InstallReferrerClient".](https://developer.android.com/reference/com/android/installreferrer/api/InstallReferrerClient)**

**If you would want to record the advertising ID of the user, you would execute the following code with the retrieved value:**

```
Map<String, String> attributionValues = new HashMap<>();
attributionValues.put(AttributionIndirectKey.AdvertisingID, "valid_advertising_id_value");
Countly.sharedInstance().attribution().recordIndirectAttribution(attributionValues);
```
