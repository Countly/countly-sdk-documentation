---
title: "SDK Development Guide > Remote Config"
id: 360037753291
url: https://support.countly.com/hc/en-us/articles/360037753291-SDK-Development-Guide
section: "Advanced"
edited_at: 2026-11-30T13:40:31Z
page: ../sdk-development-guide.md
---

## Remote Config

A/B testing and Remote Config are different features, but their SDK-related integration is interlinked.

The SDK's core utility for Remote Config and A/B testing is fetching some values from the server. Only the server decides which values to serve.

### Remote Config

- [Product Information](https://support.countly.com/hc/en-us/articles/9895605514009)

#### Exposed Methods

**Config Methods**

```text
CountlyConfig.enableRemoteConfigAutomaticTriggers()
CountlyConfig.enableRemoteConfigValueCaching()
CountlyConfig.remoteConfigRegisterGlobalCallback(callback: RCDownloadCallback)
```

**Instance Methods**

```text
CountlyInstance.downloadOmittingKeys(keysToOmit: Array<String>, callback: RCDownloadCallback)
CountlyInstance.downloadSpecificKeys(keysToInclude: Array<String>, callback: RCDownloadCallback)
CountlyInstance.downloadAllKeys(callback: RCDownloadCallback)
Map<String, RCData> CountlyInstance.getValues()
RCData CountlyInstance.getValue(key: String)
CountlyInstance.registerDownloadCallback(callback: RCDownloadCallback)
CountlyInstance.removeDownloadCallback(callback: RCDownloadCallback)
CountlyInstance.clearAll()
```

#### Implementation Details

For config method **enableRemoteConfigAutomaticTriggers**

```text
CountlyConfig.enableRemoteConfigAutomaticTriggers()
```

**Logic:** Lets the SDK download all values (a full download) by itself, in these situations:

- At the end of init, unless the SDK is in offline mode
- When "remote-config" consent is given after init
- After a device ID change, with or without merge. After a change with merge, the download waits until the merge request has been sent (see General Information)
- When the SDK leaves offline mode
- After a successful testingEnrollIntoVariant call

Each of these downloads requires "remote-config" consent. The registered callbacks are notified, as for any download.

For config method **enableRemoteConfigValueCaching**

```text
CountlyConfig.enableRemoteConfigValueCaching()
```

**Logic:** Keeps the previous values readable when they stop being the current user's.

- Without caching, the stored values are deleted after a device ID change and after a successful testingEnrollIntoVariant call
- With caching, they are kept and marked as cached: their isCurrentUsersData is false, so the app can tell that they may belong to the previous user
- The next full download replaces all stored values, cached ones included. A partial download replaces only the keys it returns

For config method **remoteConfigRegisterGlobalCallback**

```text
CountlyConfig.remoteConfigRegisterGlobalCallback(callback: RCDownloadCallback)
```

**Logic:** Registers a callback at init that is notified about every download, including the automatic ones.

- If any error is encountered while downloading, the error is returned
- On a successful download, downloaded values are returned

The callback's signature is RCDownloadCallback. And its callback method is

```text
RCDownloadCallback {
  void callback(RequestResult requestResult, String error, boolean fullValueUpdate, Map<String, RCData> downloadedValues)
}
```

**Parameters**

- requestResult: Success; NetworkIssue when the server could not be reached; Error for everything else, including a download that could not start
- error, error message. If it is null, it means there is no error
- fullValueUpdate, "true" - all values updated, "false" - a subset of values updated
- downloadedValues, the values this download returned (the delta), not the whole stored set

- RCData will be mentioned in the Storage section.

For instance method **downloadAllKeys**

```text
CountlyInstance.downloadAllKeys(callback: RCDownloadCallback)
```

**Logic:** Downloads all values (a full download).

- The download does not start, and the callbacks (the given one and the registered ones) get Error with a message, when:

  - "remote-config" consent is not given
  - the device ID is not known yet
  - the SDK is in offline mode, or the request queue still holds requests with the offline placeholder ID
  - the server's SDK Behavior Settings turned networking off
- The request is sent right away, not through the request queue (see Networking and Params). When the server can't be reached, the callbacks get NetworkIssue
- On success, the downloaded set replaces all stored values, and every value is marked as current (isCurrentUsersData true). The callbacks get Success, with fullValueUpdate true and the downloaded values
- If the device ID changed while the download was running, the answer is discarded and the callbacks get Error, because the values belong to the previous user

For instance methods **downloadSpecificKeys** and **downloadOmittingKeys**

```text
CountlyInstance.downloadSpecificKeys(keysToInclude: Array<String>, callback: RCDownloadCallback)
CountlyInstance.downloadOmittingKeys(keysToOmit: Array<String>, callback: RCDownloadCallback)
```

**Logic:** Partial downloads.

- downloadSpecificKeys asks only for the given keys. downloadOmittingKeys asks for all keys except the given ones
- When no valid key is left, the call behaves like downloadAllKeys
- The same checks and callbacks as for downloadAllKeys apply, with fullValueUpdate false
- On success, only the returned keys are replaced. Other stored values, and requested keys that the server did not return, stay as they are

For instance methods **getValues** and **getValue**

```text
Map<String, RCData> CountlyInstance.getValues()
RCData CountlyInstance.getValue(key: String)
```

**Logic:** Read the stored values. No request is made.

- getValues returns all stored values, cached ones included
- getValue returns the stored value of the key. When the key is not stored, it returns an RCData whose value is null (isCurrentUsersData true)
- A value can be of any JSON type: string, number, boolean, object or array

For instance method **registerDownloadCallback**

```text
CountlyInstance.registerDownloadCallback(callback: RCDownloadCallback)
```

**Logic:** This will add the given callback to the internal callback list

For instance method **removeDownloadCallback**

```text
CountlyInstance.removeDownloadCallback(callback: RCDownloadCallback)
```

**Logic:** This will remove given callback from the internal callback list

For instance method **clearAll**

```text
CountlyInstance.clearAll()
```

**Logic:** Deletes all stored values, cached ones included. Caching is not considered.

#### General Information

Remote Config allows app developers to change the behavior and appearance of their applications at any time by creating or updating custom key-value pairs on the Countly Server. The SDK fetches these values and stores them locally for the developer to use.

A full download (downloadAllKeys and the automatic downloads) replaces all stored values; a partial download (downloadSpecificKeys, downloadOmittingKeys) replaces only the keys it returns, as the methods above describe. Remote config values are fetched via direct requests to the server (not through the request queue). This is because the developer typically needs the response immediately to configure the app's behavior.

**Device ID changes:** after a device ID change, with or without merge, the stored values belong to the previous user. The SDK deletes them, or with value caching marks them as cached. With automatic triggers, a full download for the new ID follows. After a change with merge, that download waits until the merge request has been sent: any request for an ID the server has not seen yet creates that user, and the merge request would then merge two users instead of moving one.

**Offline mode:** no download runs while the SDK is in offline mode, or while the request queue still holds requests with the offline placeholder ID, because the values would be for the wrong user.

#### Networking and Params

The remote config fetch request has these parameters:

```text
method    : always "rc"
keys      : JSON array of the keys to fetch (downloadSpecificKeys)
omit_keys : JSON array of the keys to leave out (downloadOmittingKeys)
metrics   : the device metrics, added only if "metrics" consent is given
            (see Device Metrics)
oi        : "1" to also enroll the user in the A/B tests of the returned keys,
            only when enrollABonRCDownload is set (see A/B Testing)
```

The **method** parameter is always sent. **keys** and **omit_keys** are optional, and a request carries at most one of them. The older `method=fetch_remote_config` request is not used, because the server always enrolls the user in A/B tests on it.

Remote config fetch requests are sent to the **"/o/sdk"** endpoint (NOT /i).

```text
# Download specific keys
curl --request POST \
  --url 'https://YOUR_SERVER/o/sdk' \
  --data 'method=rc' \
  --data 'keys=["url", "limit"]' \
  --data 'metrics={...}'  # if metrics consent is given

# Download all keys
curl --request POST \
  --url 'https://YOUR_SERVER/o/sdk' \
  --data 'method=rc' \
  --data 'metrics={...}'  # if metrics consent is given
```

The response is a JSON object of keys and their values. A value can be of any JSON type:

```text
{
  "url": "https://example.com",
  "limit": 20,
  "colors": { "button": "#f77a22" }
}
```

#### Storage

Remote config values are stored persistently, in any key-value structure, for example this JSON:

```text
{
  "key": {
    "v": "value",
    "c": 0
  }
}
```

**c** parameter indicates cache. When a remote config value is cached, c value must be 0. 1 means it is fresh, new value.

RCData object contains two fields:

```text
value: any type
isCurrentUsersData: boolean
```

**isCurrentUsersData** is false for a cached value, which may belong to a previous user (see enableRemoteConfigValueCaching), and true for a value downloaded for the current user.

#### Consent

The feature depends on "remote-config" consent, and "metrics" consent decides whether the metrics are added to the fetch request (see Device Metrics).

- If consent is given after init, and automatic triggers are enabled, all values are downloaded.
- If consent is revoked, the stored values stay as they are, but no new download runs.

### A/B Testing

Users can participate in A/B tests. The server assigns every user a variant of each running test, and every remote config download already returns the assigned variant's values. **Enrolling** is what makes a user count in the test's results. Enrolling is off by default, so that the results compare users who actually used the tested value: the app enrolls users when it uses the value (getValueAndEnroll, enrollIntoABTestsForKeys), or turns on enrolling with every download (enrollABonRCDownload).

- [Product Documentation Product Documentation](https://support.countly.com/hc/en-us/articles/4416496362393)

#### Exposed Methods

**Config Methods**

```text
CountlyConfig.enrollABonRCDownload()
```

**Instance Methods**

```text
Map<String, RCData> CountlyInstance.getAllValuesAndEnroll()
RCData CountlyInstance.getValueAndEnroll(key: String)
CountlyInstance.enrollIntoABTestsForKeys(keys: Array<String>)
CountlyInstance.exitABTestsForKeys(keys: Array<String>)
Map<String, String[]> CountlyInstance.testingGetAllVariants()
Map<String, ExperimentInformation> CountlyInstance.testingGetAllExperimentInfo()
String[] CountlyInstance.testingGetVariantsForKey(key: String)
CountlyInstance.testingDownloadVariantInformation(completionCallback: RCVariantCallback)
CountlyInstance.testingDownloadExperimentInformation(completionCallback: RCVariantCallback)
CountlyInstance.testingEnrollIntoVariant(keyName: String, variantName: String, completionCallback: RCVariantCallback)
```

#### Implementation Details

For config method **enrollABonRCDownload**

```text
CountlyConfig.enrollABonRCDownload()
```

**Logic:** Off by default. When set, every remote config download also enrolls the user in the A/B tests of the keys it returns, by adding oi=1 to the fetch request.

- Without it, the SDK leaves oi out (or sends 0), and downloads enroll nobody
- Meant for apps where everyone who downloads the values also sees the tested change. Otherwise the app enrolls users when they use a value, with getValueAndEnroll or enrollIntoABTestsForKeys

For instance method **getAllValuesAndEnroll**

```text
Map<String, RCData> CountlyInstance.getAllValuesAndEnroll()
```

**Logic:** Returns all stored values, like getValues, and enrolls the user for all their keys with enrollIntoABTestsForKeys. When no value is stored, nothing is enrolled.

For instance method **getValueAndEnroll**

```text
RCData CountlyInstance.getValueAndEnroll(key: String)
```

**Logic:** Returns the stored value of the key, like getValue. If a value exists, it also enrolls the user for that key with enrollIntoABTestsForKeys.

For instance method **enrollIntoABTestsForKeys**

```text
CountlyInstance.enrollIntoABTestsForKeys(keys: Array<String>)
```

**Logic:** Enrolls the user in the A/B tests of the given keys.

- Requires the "remote-config" consent
- If no valid key is given, the call is omitted with a warning
- Omitted when the SDK is in offline mode, the request queue still holds requests with the offline placeholder ID, or the device ID is not known
- The enroll request goes through the request queue (to "/o/sdk", see Networking and Params), so that it is not lost while the device is offline. No callback

For instance method **exitABTestsForKeys**

```text
CountlyInstance.exitABTestsForKeys(keys: Array<String>)
```

**Logic:** Removes the user from the A/B tests of the given keys.

- If keys are null or empty, the user is removed from all A/B tests
- The same consent, offline mode and device ID checks as for enrollIntoABTestsForKeys apply
- The exit request goes through the request queue (to "/i"). No callback

For instance method **testingGetAllVariants**

```text
Map<String, String[]> CountlyInstance.testingGetAllVariants()
```

**Logic:** Before using this function, variants must be downloaded. This function will return all variants.

For instance method **testingGetAllExperimentInfo**

```text
Map<String, ExperimentInformation> CountlyInstance.testingGetAllExperimentInfo()
```

**Logic:** Before using this function, experiment information must be downloaded. This function will return all experiment information.

ExperimentInformation will be mentioned in the Storage section.

For instance method **testingGetVariantsForKey**

```text
String[] CountlyInstance.testingGetVariantsForKey(key: String)
```

**Logic:** Before using this function, variants must be downloaded. This function will return the variants for the given key.

- If no variants found for the specified key, null is returned.

For instance method **testingDownloadVariantInformation**

```text
CountlyInstance.testingDownloadVariantInformation(completionCallback: RCVariantCallback)
```

**Logic:** Downloads the variants of all running A/B tests.

- If the SDK is in offline mode, the request queue still holds requests with the offline placeholder ID, or the device ID is not known, the call is omitted and the callback gets Error
- The request is sent right away, not through the request queue. When the server can't be reached, the callback gets NetworkIssue
- On success, the downloaded variants replace all stored variants, and the callback gets Success

The completionCallback's signature is RCVariantCallback. And its callback method is

```text
RCVariantCallback {
  void callback(RequestResult requestResult, String error)
}
```

**Parameters**

- requestResult, one of the values Success, NetworkIssue, Error indicates result of the download
- error, error message. If it is null, it means there is no error

For instance method **testingDownloadExperimentInformation**

```text
CountlyInstance.testingDownloadExperimentInformation(completionCallback: RCVariantCallback)
```

**Logic:** Downloads information about all running A/B tests (experiments), including the user's current variant in each.

- The same checks, request handling and callback results as for testingDownloadVariantInformation apply
- On success, the downloaded experiments replace all stored experiment information

For instance method **testingEnrollIntoVariant**

```text
CountlyInstance.testingEnrollIntoVariant(keyName: String, variantName: String, completionCallback: RCVariantCallback)
```

**Logic:** Puts the user into the given variant of the A/B test of the given key, for testing.

- The same checks as for testingDownloadVariantInformation apply
- The request is sent right away, not through the request queue
- The enrollment succeeded when the server answers {"result": "Success"}. Any other answer gives the callback Error
- On success, the stored remote config values no longer match the user's variant: they are deleted, or marked as cached with value caching. With automatic triggers, all values are downloaded again. The callback gets Success

#### Networking and Params

If the configuration enrollABonRCDownload is set, the SDK adds a parameter to the remote config fetch request: `oi=1`

```text
# a remote config fetch request that also enrolls the user
curl --request POST \
  --url 'https://YOUR_SERVER/o/sdk' \
  --data 'method=rc' \
  --data ...other remote config fetch request params if any \
  --data 'oi=1'
```

Enrolling in the A/B tests of some keys, sent through the request queue to **"/o/sdk"**:

```text
# an enroll request
curl --request POST \
  --url 'https://YOUR_SERVER/o/sdk' \
  --data 'method=ab' \
  --data 'keys=["key1", "key2"]'
```

Exiting the A/B tests of some keys, sent through the request queue to **"/i"**. Without `keys`, the user leaves all tests:

```text
# an exit request
curl --request POST \
  --url 'https://YOUR_SERVER/i' \
  --data 'method=ab_opt_out' \
  --data 'keys=["key1"]'
```

Here is a request that fetches all variants, sent directly to **"/o/sdk"**. It has no parameter other than method:

```text
# a variants fetch request
curl --request POST \
  --url 'https://YOUR_SERVER/o/sdk' \
  --data 'method=ab_fetch_variants'
```

And the response would look like this:

```text
{
  "key1": [
    {
      "name": "variant1",
      "value": "value1"
    },
    {
      "name": "variant2",
      "value": "value2"
    }
  ],
  "key2": [
    {
      "name": "variant1",
      "value": "value1"
    }
  ]
}
```

Here is a request that fetches all experiment information, sent directly to **"/o/sdk"**. It has no parameter other than method:

```text
# an experiment information fetch request
curl --request POST \
  --url 'https://YOUR_SERVER/o/sdk' \
  --data 'method=ab_fetch_experiments'
```

And the response would look like this, this will return a json array:

```text
[
  {
    "id": "experiment_id_1",
    "name": "Experiment Name 1",
    "description": "Description for Experiment 1",
    "currentVariant": "variant_A",
    "variants": {
      "variant_A": {
        "property_key_1": "property_value_1",
        "property_key_2": "property_value_2"
      },
      "variant_B": {
        "property_key_1": "property_value_3",
        "property_key_2": "property_value_4"
      }
    }
  },
  {
    "id": "experiment_id_2",
    "name": "Experiment Name 2",
    "description": "Description for Experiment 2",
    "currentVariant": "variant_B",
    "variants": {
      "variant_A": {
        "property_key_1": "property_value_5",
        "property_key_2": "property_value_6"
      },
      "variant_B": {
        "property_key_1": "property_value_7",
        "property_key_2": "property_value_8"
      }
    }
  }
]
```

Here is a request that enrolls the user into a variant, sent directly to **"/i"**:

```text
# an enrolling into a variant request
curl --request POST \
  --url 'https://YOUR_SERVER/i' \
  --data 'method=ab_enroll_variant' \
  --data 'key=keyName' \
  --data 'variant=variantName'
```

A successful enrollment is answered with:

```text
{
  "result": "Success"
}
```

#### Storage

AB Testing is not stored persistently. Variants and experiment information are stored in memory in a key-value pair structure like Map.

Variants are stored in a string and string array structured map where key is remote config key name and value is variants name that is specified for that remote config key.

```text
// Key-value structure
key1: [variant1, variant2]
key2: [variant3, variant4]
```

Experiment information is stored in a string and ExperimentInformation structured map where key is experiment id and value is ExperimentInformation structure:

```text
ExperimentInformation:
  experimentID: id of the experiment, string
  experimentName: name of the experiment, string
  experimentDescription: description of the experiment, string
  currentVariant: the user's variant in that experiment, string (null when the
    user is not enrolled)
  variants: the experiment's variants, keyed by variant name. Each one maps the
    remote config keys that the variant sets to their values
```

#### Consent

The feature depends on "remote-config" consent.

If consent is revoked, in memory values are not cleared.
