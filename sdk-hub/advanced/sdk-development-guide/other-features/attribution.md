---
title: "SDK Development Guide > Other Features > Attribution"
id: 360037753291
url: https://support.countly.com/hc/en-us/articles/360037753291-SDK-Development-Guide
section: "Advanced"
edited_at: 2026-11-30T13:40:31Z
page: ../../sdk-development-guide.md
---

### Attribution

Attribution allows attributing installs from specific campaigns.

There are 2 forms of attribution: directAttribution and indirectAttribution.

There should be a way to provide them during init and there should be a way to provide them after init. Values given in the config are recorded at the end of init.

These values are sent in a separate request, which goes into the request queue right away.

This requires "attribution" consent; without it, the calls are ignored.

What the server does with them: the server's attribution feature (campaigns created in the dashboard) counts the install for the campaign, stores the campaign on the user's profile, and sends the campaign's postbacks to ad networks. A user is attributed once; later attributions are ignored unless the server allows reassigning campaigns, which it always does for web apps.

#### Exposed Methods

**Config Methods**

```text
CountlyConfig.setDirectAttribution(campaignType: String, campaignData: String)
```

**Instance Methods**

```text
CountlyInstance.recordDirectAttribution(campaignType: String, campaignData: String)
```

#### Direct Attribution

With this the dev is able to provide 2 String values: "Campaign type" and "Campaign data". The "type" determines for what purpose the attribution data is provided. Depending on the type, the expected data will differ, but usually that will be a string representation of a json object.

There is one type: "countly". That type expects the data to look like following: '{"cid":"[PROVIDED_CAMPAIGN_ID]", "cuid":"[PROVIDED_CAMPAIGN_USER_ID]"}'. The inserted values would be retrieved from install attribution, for example from the install referrer of the store.

The call to record it is recordDirectAttribution (see Exposed Methods); browser SDKs take the campaign ID and the click ID instead (see below).

If the provided type is "countly", the data string is a stringified JSON object that has 2 values: "cid", the Campaign ID, and "cuid", the Campaign user ID (the ID of the user's click on the campaign link).

- An empty type or data, data that is not valid JSON, or a type other than "countly" produces a warning, and nothing is sent.
- The "Campaign ID" value is mandatory. If it has no valid value, the call is ignored with a warning.
- The "Campaign user ID" value is optional and if it is missing or invalid, only the "Campaign ID" value should be sent.

The param for the campaign ID should be added as:

```text
"&campaign_id=[PROVIDED_CAMPAIGN_ID]"
```

The param for the campaign user ID should be added as:

```text
"&campaign_user=[PROVIDED_CAMPAIGN_USER_ID]"
```

The server records the install only for a campaign that exists in the app. When a campaign user ID is sent, it must be the ID of a click the server recorded for that campaign; with an unknown one, the server records nothing. The campaign ID `cly_organic` records an organic install.

The type "_special_test" is reserved for internal tests: its data is sent, URL-encoded, in an `attribution_data` parameter, which the server does not store. New SDKs don't need to offer it.

**Browser SDKs:** a campaign link sends the visitor to the website with `cly_id` (the campaign ID) and `cly_uid` (the click ID) in the page URL. The SDK stores both when the page loads. Its direct attribution call takes the campaign ID and the click ID as arguments, uses the stored values when they are not given, and falls back to `cly_organic` when there is no campaign at all. The site calls it at the moment of the conversion, for example after a sign-up.

#### Indirect Attribution

With this the dev is able to provide a map/dictionary of String to String values. This allows multiple values to be provided.

Common values that would be provided here would be IDFA (for iOS) and AdvertisingId (for Android).

Each usable value will have a predefined key that has to be used. IDFA will need to be provided with the "idfa" key and Advertising ID will need to be provided with the "adid" key. These keys have to be provided by the SDK as "constant" variables or some other convenient way where the developer is not setting the final key manually.

The pseudo code for recording indirect attribution would look something like this:

```text
Map<String, String> attributionValues = new HashMap<>();
attributionValues.put(AttributionIndirectKey.AdvertisingID, getAdvertisingID());
Countly.recordIndirectAttribution(attributionValues);
```

The map/dictionary with valid key-value pairs will then be transformed into a JSON object, which is set to the "aid" param and queued right away.

Each key-value pair should be validated. If the key or value is either null, undefined or empty string, that key-value pair should be removed from the map/dictionary and a warning is logged.

It should not be validated if the provided keys are part of our officially supported ones ("idfa" and "adid" at the time of writing). Just that the keys and their values are legitimate values.

If no valid pair is left after the validation, the call is ignored with a warning.

The call to record this value should be named something similar to "recordIndirectAttribution".

The server stores each value on the user's profile in lowercase, together with its MD5 and SHA-1 hashes, so that ad networks can match their own IDs to the user.

Browser SDKs don't offer indirect attribution, as browsers have no advertising IDs.

The param in the request would look something like:

```text
&aid={"adid":[PROVIDED_ATTRIBUTION_ID], "idfa":[PROVIDED_IDFA_VALUE]}
```

Or:

```text
&aid={"adid":[PROVIDED_ATTRIBUTION_ID]}
```

Or:

```text
&aid={"idfa":[PROVIDED_IDFA_VALUE]}
```

Or:

```text
&aid={"rndid":[SOME_OTHER_ID_VALUE]}
```
