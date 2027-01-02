---
title: "Event Tracking"
id: 21670133373212
url: https://support.countly.com/hc/en-us/articles/21670133373212-Event-Tracking
section: "Quick Access"
edited_at: 2026-12-28T08:34:44Z
---

# Event Tracking

> [!NOTE]
> This integration guide includes selected snippets from the SDK spec documentation. For more detail, always check the spec documentation of your specific SDK.

Any user action you track is called an Event. It is the core data that you send to your server.

An event consists of these parameters:

- **key** - the name of the event (mandatory)
- **count** - number of events (optional) (defaults to 1)
- **sum** - sum/number to report with the event (optional)
- **dur** - duration expressed in seconds (optional)
- **segmentation** - an object with key/value pairs (optional)

To understand how you can leverage Events in your dashboard, check the guide below:

- [Events](https://support.countly.com/hc/en-us/articles/4403721560857)

---

You can record an Event like this:

**For Web:**

**Asynchronous**

```javascript
Countly.q.push(['add_event',{
  "key": "item purchase",
  "count": 1,
  "sum": 0,
  "dur": 0,
  "segmentation": {
    "item_name": "rolex"
  }
}]);
```

**Synchronous**

```javascript
Countly.add_event({
  "key": "item purchase",
  "count": 1,
  "sum": 0,
  "dur": 0,
  "segmentation": {
    "item_name": "rolex"
  }
});
```

**For Android:**

```java
Map<String, Object> segmentation = new ConcurrentHashMap<>();
segmentation.put("item_name", "rolex");

Countly.sharedInstance().events().recordEvent("item purchase", segmentation, 1, 0, 0);
```

**For iOS:**

**Objective-C**

```objectivec
NSDictionary* dict = @{@"item_name": @"rolex"};

[Countly.sharedInstance recordEvent:@"item purchase" segmentation:dict count:1 sum:0];
```

**Swift**

```swift
let dict : Dictionary<String, Any> = ["item_name": "rolex"]

Countly.sharedInstance().recordEvent("item purchase", segmentation:dict, count:1, sum:0)
```

**For Swift:**

```swift
Countly.shared.events.recordEvent("item purchase", segmentation: ["item_name": "rolex"], count: 1, sum: 0)
```

**For Node:**

```javascript
Countly.add_event({
  "key": "item purchase",
  "count": 1,
  "sum": 0,
  "dur": 0,
  "segmentation": {
    "item_name": "rolex"
  }
});
```

**For Flutter:**

```java
Map<String, Object>? segmentation = {
  'item_name': '7',
};

Countly.instance.events.recordEvent('item purchase', segmentation, 1, 0, 0);
```

**For Dart:**

```java
final sdk = Countly.defaultInstance!;

await sdk.events.record(
  key: 'item purchase',
  count: 1,
  sum: 0,
  dur: 0,
  segmentation: {
    'item_name': 'rolex',
  },
);
```

**For HarmonyOS:**

```typescript
const segmentation: Record<string, string> = { 'item_name': 'rolex' };

await Countly.sharedInstance().events.recordEvent('item purchase', segmentation, 1, 0, 0);
```

**For React Native:**

```javascript
Countly.events.recordEvent("item purchase", { item_name: "rolex" }, 1, 0)
```

**For Windows:**

```csharp
Segmentation segmentation = new Segmentation();
segmentation.Add("item_name", "rolex");

await Countly.RecordEvent("item purchase", 1, 0, 0, segmentation);
```

**For Unity:**

```csharp
Dictionary<string, object> segmentation = new Dictionary<string, object>();
segmentation.Add("item_name", "rolex");

await Countly.Instance.Events.RecordEventAsync(key: "item purchase", segmentation: segmentation, count: 1, sum: 0, duration: 0);
```

**For Java:**

```java
HashMap<String, Object> segmentation = new HashMap<String, Object>();
segmentation.put("item_name", "rolex");

Countly.instance().events().recordEvent("item purchase", segmentation, 1, 0.0, 0.0);
```

**For C++:**

```cpp
std::map<std::string, std::string> segmentation;
segmentation["item_name"] = "rolex";

cly::Countly::getInstance().RecordEvent("item purchase", segmentation, 1, 0, 0);
```

**For GTM:**

![The Record Event action of the GTM template with an event key and segmentation](https://support.countly.com/hc/article_attachments/32879294455452)

**For API Call:**

```bash
curl --request POST \
--url 'https://YOUR_SERVER/i' \
--header 'Accept: application/json' \
--header 'Content-Type: application/x-www-form-urlencoded' \
--data 'app_key=APP_KEY' \
--data 'device_id=DEVICE_ID' \
--data 'timestamp=TIMESTAMP' \
--data 'hour=HOUR' \
--data 'dow=DAYOFTHEWEEK' \
--data 'tz=TIMEZONE'
--data 'events=[{"key":"EVENT_NAME","count":EVENT_COUNT,"sum":EVENT_SUM,"dur":EVENT_DUR,"segmentation":EVENT_SEGMENTATION}]'
```

You should expect the response to be:

```bash
# 200
{
  "result": "Success"
}
```

**For Web, Android, iOS, Swift, Node, Flutter, Dart, HarmonyOS, React Native, Windows, Unity, Java, C++, GTM:**

If you want to learn more about the feature integration and settings, have a look at the SDK documentation below:

**For Web:**

- [Events](https://support.countly.com/hc/en-us/articles/360037441932#h_01HABTQ4372X2H7D62SXF5ZW8R)

**For Android:**

- [Events](https://support.countly.com/hc/en-us/articles/360037754031#h_01HAVQDM5T91A747VG56537NN9)

**For iOS:**

- [Events](https://support.countly.com/hc/en-us/articles/360037753511#h_01HAVHW0RP28BREFV5E1HC97DM)

**For Swift:**

- [Events](https://support.countly.com/hc/en-us/articles/31734326636572#h_01M74QBNDVQDQM8P4MFEEVQTVZ)

**For Node:**

- [Events](https://support.countly.com/hc/en-us/articles/360037442892#h_01HABTSEDFRP0KEF7CKVC9F0EN)

**For Flutter:**

- [Events](https://support.countly.com/hc/en-us/articles/360037944212#h_01H930GAQ5NTNH59KY6FB5CCEN)

**For Dart:**

- [Events](https://support.countly.com/hc/en-us/articles/25623697635356#h_01H930GAQ5NTNH59KY6FB5CCEN)

**For HarmonyOS:**

- [Events](https://support.countly.com/hc/en-us/articles/27089854037276#h_01HND_EVENTS)

**For React Native:**

- [Events](https://support.countly.com/hc/en-us/articles/360037813231#h_01HAVQNJQR1DMRFF2T44003S59)

**For Windows:**

- [Events](https://support.countly.com/hc/en-us/articles/360037754691#h_01HABTXQF8MKDPZ7J8JRS7AAEJ)

**For Unity:**

- [Events](https://support.countly.com/hc/en-us/articles/360037813851#h_01HABTZ3149D9QF1CGYMK66JRV)

**For Java:**

- [Events](https://support.countly.com/hc/en-us/articles/360037813891#h_01HABV0K6C0FGCV0NJV59ZFJSC)

**For C++:**

- [Events](https://support.countly.com/hc/en-us/articles/4416163384857#h_01HABV267TYQ6567PAZ1D2BE81)

**For GTM:**

- [Events](https://support.countly.com/hc/en-us/articles/26404933988121#h_01HHNS9CX3XMFQ7BQNDNZZV6DM)
