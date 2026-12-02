---
title: "Remote Config and A/B Testing"
id: 21729667311388
url: https://support.countly.com/hc/en-us/articles/21729667311388-Remote-Config-and-A-B-Testing
section: "Quick Access"
edited_at: 2026-12-02T01:06:07Z
---

# Remote Config and A/B Testing

> [!NOTE]
> This integration guide includes selected snippets from the SDK spec documentation. For more detail, always check the spec documentation of your specific SDK.

Remote Config and A/B Testing are two powerful tools to optimize your app experience without code changes or app updates.

> [!NOTE]
> The Remote Config and A/B Testing features are available in [Countly Enterprise](https://count.ly/enterprise-edition) and as an add-on in [Flex](https://countly.com/flex).

---

### Remote Config

Remote Config lets you update how your app works or looks without requiring a new release by fetching dynamic key-value data from your Countly server. These values can be personalized based on user data, ensuring a tailored experience for every user.

To understand how you can leverage Remote Config in your dashboard, check the guide below:

- [Remote Config](https://support.countly.com/hc/en-us/articles/9895605514009)

#### Downloading Values

**For Web, Android, iOS, Swift, Node, Flutter, HarmonyOS, Java:**

To turn on automatic Remote Config value downloads during SDK init and device ID changes:

**For React Native, Unity, C++:**

To download Remote Config values directly:

**For Web:**

**Asynchronous**

```javascript
// Before init
Countly.remote_config = true;
```

**Synchronous**

```javascript
Countly.init({
  app_key: "APP_KEY",
  url: "SERVER_URL",
  remote_config: true,
});
```

**For Android:**

```java
config.enableRemoteConfigAutomaticTriggers();
```

**For iOS:**

**Objective-C**

```objectivec
config.enableRemoteConfigAutomaticTriggers = YES;
```

**Swift**

```swift
config.enableRemoteConfigAutomaticTriggers = true
```

**For Swift:**

```swift
config.enableRemoteConfigAutomaticTriggers = true
```

**For Node:**

```javascript
Countly.init({
  app_key: "APP_KEY",
  url: "SERVER_URL",
  remote_config: true,
});
```

**For Flutter:**

```java
config.enableRemoteConfigAutomaticTriggers();
```

**For HarmonyOS:**

```typescript
// during init
config.remoteConfig.enableAutomaticTriggers();

// or download manually after init
await Countly.sharedInstance().remoteConfig.downloadAllKeys(null);
await Countly.sharedInstance().remoteConfig.downloadOmittingKeys(['key1'], null);
```

**For React Native:**

```javascript
await Countly.remoteConfig.update();

await Countly.remoteConfig.updateForKeysOnly(["key1", "key2"]);
await Countly.remoteConfig.updateExceptKeys(["key1", "key2"]);
```

**For Unity:**

```cpp
await Countly.Instance.RemoteConfigs.Update();
```

**For Java:**

```java
config.enableRemoteConfigAutomaticTriggers();
```

**For C++:**

```cpp
cly::Countly.getInstance().updateRemoteConfig();
```

**For API Call:**

To fetch remote config values from the server:

```bash
curl --request POST \
  --url 'https://YOUR_SERVER/o/sdk' \
  --header 'Accept: application/json' \
  --header 'Content-Type: application/x-www-form-urlencoded' \
  --data 'app_key=APP_KEY' \
  --data 'device_id=DEVICE_ID' \
  --data 'method=rc' \
  --data 'keys=["keys","include"]' \ # Optional
  --data 'omit_keys=["keys", "except"]' \ # Optional
  --data 'timestamp=TIMESTAMP' \
  --data 'hour=HOUR' \
  --data 'dow=DAYOFTHEWEEK'
```

You should expect the responses to be:

```bash
# 200
{
  "key1": "value1",
  "key2": "value2",
  ...
}

# 200 - No remote config values
{}
```

#### Accessing Values

To use dowloaded Remote Config values:

**For Web:**

**Asynchronous**

```javascript
Countly.q.push(() => { 
  var remoteConfigValues = Countly.get_remote_config();
});
```

**Synchronous**

```javascript
var remoteConfigValues = Countly.get_remote_config();
```

**For Android:**

```java
Map<String, RCData> remoteConfigValues = Countly.sharedInstance().remoteConfig().getAllValues();
```

**For iOS:**

**Objective-C**

```objectivec
NSDictionary<NSString*, CountlyRCData*> *remoteConfigValues = [Countly.sharedInstance.remoteConfig getAllValues];
```

**Swift**

```swift
let remoteConfigValues = Countly.sharedInstance().remoteConfig.getAllValues()
```

**For Swift:**

```swift
let remoteConfigValues = Countly.shared.remoteConfig.getAllValues()
```

**For Node:**

```javascript
var remoteConfigValues = Countly.get_remote_config();
```

**For Flutter:**

```java
Map<String, RCData> remoteConfigValues = await Countly.instance.remoteConfig.getAllValues();
```

**For HarmonyOS:**

```typescript
const remoteConfig = Countly.sharedInstance().remoteConfig;

const single: RCData | null = remoteConfig.getValue('KeyName');
const all: Record<string, RCData> = remoteConfig.getValues();
```

**For React Native:**

```javascript
const remoteConfigValue = await Countly.remoteConfig.getValue("KeyName");

await Countly.remoteConfig.clearValues();
```

**For Unity:**

```csharp
Dictionary<string, object> remoteConfigValues = Countly.Instance.RemoteConfigs.Configs;
```

**For Java:**

```java
Map<String,RCData> remoteConfigValues = Countly.instance().remoteConfig().getValues();
```

**For C++:**

```cpp
nlohmann::json remoteConfigValue = cly::Countly.getInstance().getRemoteConfigValue("KeyName");
```

**For API Call:**

Remote Config values can either be cached after download for later access or accessed immediately upon download.

**For Web, Android, iOS, Swift, Node, Flutter, HarmonyOS, React Native, Unity, Java, C++:**

If you want to learn more about the feature integration and settings, have a look at the SDK documentation below:

**For Web:**

- [Remote Config](https://support.countly.com/hc/en-us/articles/360037441932#h_01HABTQ438YJDHDMKPS8X3YK99)

**For Android:**

- [Remote Config](https://support.countly.com/hc/en-us/articles/360037754031#h_01HAVQDM5VZMRFC551YX1JQSZR)

**For iOS:**

- [Remote Config](https://support.countly.com/hc/en-us/articles/360037753511#h_01HAVHW0RRBKC5DT7Z5HYY70KQ)

**For Swift:**

- [Remote Config](https://support.countly.com/hc/en-us/articles/31734326636572#h_01M74QBNF9GJSBX58RD2PBEJ40)

**For Node:**

- [Remote Config](https://support.countly.com/hc/en-us/articles/360037442892#h_01HABTSEDG6E0VY2C0FHBGVMGV)

**For Flutter:**

- [Remote Config](https://support.countly.com/hc/en-us/articles/360037944212#h_01H930GAQ6GWEATBC0DAVDHW7R)

**For HarmonyOS:**

- [Remote Config](https://support.countly.com/hc/en-us/articles/27089854037276#h_01HND_REMOTECONFIG)

**For React Native:**

- [Remote Config](https://support.countly.com/hc/en-us/articles/360037813231#h_01HAVQNJQSE9AD9KM7WS7R68J8)

**For Unity:**

- [Remote Config](https://support.countly.com/hc/en-us/articles/360037813851#remote-config)

**For Java:**

- [Remote Config](https://support.countly.com/hc/en-us/articles/360037813891#h_01HE5J5B7V6DSCZWS0KMDV63WY)

**For C++:**

- [Remote Config](https://support.countly.com/hc/en-us/articles/4416163384857#h_01HABV267VNJC6W50CSMZAGN5S)

### A/B Testing

Building on Remote Config, A/B Testing empowers you to safely experiment with Remote Config values for running tests and measuring results to make data-driven decisions.

To understand how you can leverage A/B Testing in your dashboard, check the guide below:

- [A/B Testing](https://support.countly.com/hc/en-us/articles/4416496362393)
- [Adaptive Variables](https://support.countly.com/hc/en-us/articles/30510236105756)

**For Web, Node, Unity, C++:**

SDK will automatically enroll eligible users to A/B tests by default.

**For Android, iOS, Swift, Flutter, HarmonyOS, React Native, Java:**

To turn on automatic test participation upon Remote Config downloads:

**For Android:**

```java
config.enrollABOnRCDownload();
```

**For iOS:**

**Objective-C**

```objectivec
config.enrollABOnRCDownload = YES;
```

**Swift**

```swift
config.enrollABOnRCDownload = true
```

**For Swift:**

```swift
config.enrollABOnRCDownload = true
```

**For Flutter:**

```java
config.enrollABOnRCDownload();
```

**For HarmonyOS:**

```typescript
// during init
config.remoteConfig.enrollABonDownload();

// or enroll explicitly post-init
await Countly.sharedInstance().remoteConfig.enrollIntoABTestsForKeys(['key1', 'key2']);
```

**For React Native:**

```javascript
// from version 26.8.0; earlier versions enroll by default
countlyConfig.enrollABOnRCDownload();
```

**For Java:**

```java
config.enrollABOnRCDownload();
```

**For API Call:**

To automatically enroll users in A/B Tests when fetching Remote Config values, add the following line to your fetch request:

```bash
  --data 'oi=1' \
```

The expected response format is the same as that of a standard fetch request.

**For Web, Android, iOS, Swift, Node, Flutter, HarmonyOS, Java:**

If you want to learn more about the feature integration and settings, have a look at the SDK documentation below:

**For Web:**

- [A/B Testing](https://support.countly.com/hc/en-us/articles/360037441932#h_01HABTQ438D3D1TEAHTRB8TG1M)

**For Android:**

- [A/B Testing](https://support.countly.com/hc/en-us/articles/360037754031#h_01HC29WSH81A3XXAQ8V2CJBTK6)

**For iOS:**

- [A/B Testing](https://support.countly.com/hc/en-us/articles/360037753511#h_01HAVHW0RRC18XJXE2N7R89CT0)

**For Swift:**

- [A/B Testing](https://support.countly.com/hc/en-us/articles/31734326636572#h_01M74QBNFGGTS0ARF7DBG8AT2S)

**For Node:**

- [A/B Testing](https://support.countly.com/hc/en-us/articles/360037442892#h_01HABTSEDGWZWG88ZMC5YAZY9G)

**For Flutter:**

- [A/B Testing](https://support.countly.com/hc/en-us/articles/360037944212#h_01H930GAQ6KZKGR0NMP6QM2JW6)

**For HarmonyOS:**

- [A/B Testing](https://support.countly.com/hc/en-us/articles/27089854037276#h_01HND_ABTESTING)

**For Java:**

- [A/B Testing](https://support.countly.com/hc/en-us/articles/360037813891#h_01HE7H1PHM3HJ82YDSYJWQZKNH)
