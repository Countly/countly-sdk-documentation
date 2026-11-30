---
title: "SDK Development Guide > User Profiles"
id: 360037753291
url: https://support.countly.com/hc/en-us/articles/360037753291-SDK-Development-Guide
section: "Advanced"
edited_at: 2026-11-30T13:40:31Z
page: ../sdk-development-guide.md
---

## User Profiles

### Exposed Methods

**Config Methods**

```text
CountlyConfig.setUserProperties(userProperties: Map<String, Object>)
```

**Instance Methods**

```text
CountlyInstance.setProperty(key: String, value: Object)
CountlyInstance.setProperties(data: Map<String, Object>)
CountlyInstance.increment(key: String)
CountlyInstance.incrementBy(key: String, value: Number)
CountlyInstance.multiply(key: String, value: Number)
CountlyInstance.saveMax(key: String, value: Number)
CountlyInstance.saveMin(key: String, value: Number)
CountlyInstance.setOnce(key: String, value: String)
CountlyInstance.push(key: String, value: String)
CountlyInstance.pushUnique(key: String, value: String)
CountlyInstance.pull(key: String, value: String)
CountlyInstance.save()
CountlyInstance.clear()
```

### General Information

User Profiles allows attaching identity and behavioral data to a device ID. Both predefined standard fields and arbitrary custom properties are supported. All changes are batched in memory and sent to the server explicitly via save(), or automatically (see save).

All fields are optional. If a null value is provided for any property, the SDK ignores it and logs a warning. Setting a property to an empty string signals deletion: the SDK sends a JSON null for that key so the server removes it (the server also accepts an empty string).

Custom properties support MongoDB-style modifier operations (increment, multiply, array push/pull, etc.) that are applied server-side. Repeated calls of the same modifier on the same key are combined locally and sent together on save() (see Combining Changes).

**Order with events:** the server stores every event together with the profile values the user had at that moment. So before an event is recorded, the SDK saves the pending profile changes, and before a profile request is queued, the SDK moves the events recorded so far into a request. Each event then reaches the server after the profile changes made before it, and before the ones made after it.

**Combining Changes:** until save, the SDK combines the changes of each key:

- A new value set for a key replaces the pending one.
- The same modifier called again on the same key is combined: increments add up, multiplications multiply, saveMax keeps the highest value and saveMin the lowest, setOnce keeps the first value, and push, pushUnique and pull collect all values in call order.
- A different change for a key that already has a pending one (another modifier, or a new value) makes the SDK save the pending changes first, then queue the new one. Both are applied in call order; the server can't apply two different modifiers to the same property in one request.

**What the server keeps:** the server stores at most 20 custom properties per user by default (its "Maximum number of custom properties" setting). A new custom property beyond that is dropped; existing ones can still be updated. An array property keeps the latest 50 values by default.

### Implementation Details

For config method **setUserProperties**

```text
CountlyConfig.setUserProperties(userProperties: Map<String, Object>)
```

**Valid values:** the keys and values of setProperties. A null or empty map is ignored with a warning.

**Logic:** Gives user properties that the SDK sends right after init, for example the plan of a user the app already knows at start. At the end of init, the SDK applies the map as setProperties does and then saves it (see save), so the rules of both apply.

For instance method **setProperty**

```text
CountlyInstance.setProperty(key: String, value: Object)
```

**Valid values:** value: String, Number, Boolean, or null (null is ignored with a warning; empty string signals deletion)

**Logic:** Queues a single property change. Delegates to setProperties() internally. Predefined keys are stored at the top level; all other keys are stored under "custom".

For instance method **setProperties**

```text
CountlyInstance.setProperties(data: Map<String, Object>)
```

**Valid values:** Values: String, Number, Boolean, or null/empty string (see logic)

**Predefined keys**

- "name" - full name (String)
- "username" - username/handle (String)
- "email" - email address (String)
- "organization" - company or org name (String)
- "phone" - phone number (String)
- "picture" - URL to profile picture (String, limit: maxValueSizePicture, 4096 chars by default)
- "picturePath" - path to a local image file (PNG, GIF or JPEG), uploaded with the request instead of a URL (limit: maxValueSizePicture)
- "gender" - gender (String, e.g. "M", "F")
- "byear" - birth year (Integer; other values are ignored with a warning)

**Logic:** Queues multiple property changes in a single call.

- Predefined string values are truncated to the maxValueSize limit (256 chars by default), except "picture" and "picturePath", which use the maxValueSizePicture limit (4096 chars by default, see SDK Internal Limits)
- Null values are ignored with a warning
- Empty string value sends JSON null for that key, deleting the property on the server
- Custom property keys are truncated to maxKeyLength, and string values to maxValueSize
- Custom properties are stored under a nested "custom" JSON object
- Custom property keys are checked against the upb/upw filter lists before queuing
- Changes are combined with the pending ones (see Combining Changes) and are NOT sent until save() is called (or triggered automatically)

For instance method **increment**

```text
CountlyInstance.increment(key: String)
```

**Logic:** Increments the numeric value of a custom property by 1. Wire modifier: $inc with value 1. Pending increments of the same key add up.

For instance method **incrementBy**

```text
CountlyInstance.incrementBy(key: String, value: Number)
```

**Valid values:** value is numeric (integer or double)

**Logic:** Increments the numeric value of a custom property by the given amount. Wire modifier: $inc with the given value. Pending increments of the same key add up.

For instance method **multiply**

```text
CountlyInstance.multiply(key: String, value: Number)
```

**Valid values:** value is numeric (integer or double)

**Logic:** Multiplies the numeric value of a custom property by the given amount. Wire modifier: $mul. Pending multiplications of the same key multiply together.

For instance methods **saveMax / saveMin**

```text
CountlyInstance.saveMax(key: String, value: Number)
CountlyInstance.saveMin(key: String, value: Number)
```

**Logic:** Saves the value only if it is greater (saveMax) or less (saveMin) than the current server-side value. Useful for tracking high scores or minimums. Wire modifiers: $max / $min. Of the pending calls for the same key, the highest (saveMax) or lowest (saveMin) value is sent.

For instance method **setOnce**

```text
CountlyInstance.setOnce(key: String, value: String)
```

**Logic:** Sets the value only if the property does not already exist on the server. Has no effect if the property is already set. Wire modifier: $setOnce. Of the pending calls for the same key, the first value is kept.

For instance method **push**

```text
CountlyInstance.push(key: String, value: String)
```

**Logic:** Appends a value to an array property, allowing duplicates. Multiple push calls on the same key before save() accumulate into an array. Wire modifier: $push

For instance method **pushUnique**

```text
CountlyInstance.pushUnique(key: String, value: String)
```

**Logic:** Appends a value to an array property only if it is not already present (set semantics). Multiple pushUnique calls on the same key before save() accumulate into an array. Wire modifier: $addToSet

For instance method **pull**

```text
CountlyInstance.pull(key: String, value: String)
```

**Logic:** Removes all occurrences of a value from an array property. Multiple pull calls on the same key before save() accumulate into an array. Wire modifier: $pull

For instance method **save**

```text
CountlyInstance.save()
```

**Logic:** Sends all pending user property changes to the server.

- First moves the recorded events into a request (see Order with events)
- Serializes predefined and custom properties into a JSON object sent as "user_details"
- Custom modifiers are nested under the "custom" key, as an object per property that holds the modifier and its value (see Networking and Params)
- After queuing, the pending changes are cleared
- Requires "users" consent; without it, the pending changes are discarded
- Does nothing when there are no pending changes

The SDK also saves automatically:

- before an event is recorded
- before the begin_session, session update and end_session requests
- on every tick of the update timer (setUpdateSessionTimerDelay, see Init Configuration)
- before a device ID change, so that the changes stay with the previous ID
- when the pending changes reach the "upcl" limit (see SDK Behavior Settings)
- at the end of init, when the config gave user properties

For instance method **clear**

```text
CountlyInstance.clear()
```

**Logic:** Discards all queued user property changes without sending them. Does not affect properties already persisted on the server.

Internal limits:

```text
Custom property key length:   truncated to maxKeyLength (default 128 chars)
Custom property value length: truncated to maxValueSize (default 256 chars)
  Exception: "picture" URL and "picturePath" use maxValueSizePicture (default 4096 chars)
  instead of maxValueSize
User property cache limit:    number of pending user property changes that
  triggers an automatic save (default 100, configurable via server setting "upcl")
```

SDK Behavior Settings:

```text
upb (user property blacklist) — String array, default: empty
  Custom property keys in this list are silently dropped before queuing.
  An empty list is ignored. If both are non-empty, upb takes precedence.

upw (user property whitelist) — String array, default: empty
  Only custom property keys in this list are accepted; all others are silently dropped.
  Has no effect while a non-empty upb is set.

upcl (user property cache limit) — Integer, default: 100
  When the pending user property changes reach this number, the SDK saves them
  automatically. Pending changes are never dropped because of this limit.
```

### Consent

The feature depends on "users" consent. Without it, user property calls are ignored, and pending changes are not sent.

Orientation change tracking also requires "users" consent. If consent is revoked, orientation events stop being recorded.

### Networking and Params

User profile data is sent as a single user_details parameter containing a JSON object. The request is added to the standard request queue and sent to the /i endpoint.

```text
user_details: JSON object containing predefined fields and a nested "custom" object

Example (decoded):
{
  "name": "Jane Doe",
  "email": "jane@example.com",
  "byear": 1990,
  "phone": null,
  "custom": {
    "level": 5,
    "nickname": null,
    "score": { "$inc": 10 },
    "badges": { "$push": ["gold", "silver"] },
    "tags": { "$addToSet": ["beta"] },
    "old_tags": { "$pull": ["alpha"] },
    "first_login": { "$setOnce": "2026-10-29" }
  }
}
```

```text
curl --request POST \
  --url 'https://YOUR_SERVER/i' \
  --data 'user_details={"name":"Jane Doe","email":"jane@example.com","custom":{"level":5,"score":{"$inc":10}}}'
```

Modifier operations ($inc, $mul, $max, $min, $setOnce, $push, $addToSet, $pull) are nested under the custom key per property: each modified property maps to an object that holds one modifier and its value, for example `"score": {"$inc": 10}`. Array modifiers ($push, $addToSet, $pull) send their accumulated values as arrays.

A null value (or an empty string) deletes the property: "phone" and "nickname" in the example above.

A local picture (picturePath) is uploaded as a file in the same request (multipart/form-data). The server accepts PNG, GIF and JPEG images and stores them as the user's picture.
