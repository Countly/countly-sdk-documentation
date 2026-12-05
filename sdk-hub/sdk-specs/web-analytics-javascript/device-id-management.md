---
title: "Web analytics (JavaScript) > Device ID Management"
id: 360037441932
url: https://support.countly.com/hc/en-us/articles/360037441932-Web-analytics-JavaScript
section: "SDK Specs"
edited_at: 2026-12-03T06:39:45Z
page: ../web-analytics-javascript.md
---

## Device ID Management

### Retrieving Current Device ID

Countly offers a convenience method (`get_device_id`) for you to get the current user's device ID:

```javascript
var id = Countly.get_device_id();
```

SDK records the type of an ID. These types are:

- `DEVELOPER_SUPPLIED`
- `SDK_GENERATED`
- `TEMPORARY_ID`

`DEVELOPER_SUPPLIED` device ID means this ID was assigned by your internal logic. `SDK_GENERATED` device ID means the ID was generated randomly by the SDK, and `TEMPORARY_ID` device ID means the SDK is in offline mode.

You can get the device ID type of a user by calling the `get_device_id_type` function:

```javascript
var idType = Countly.get_device_id_type();
```

You can use the `DeviceIdType` enums to evaluate the device ID type you retrieved:

```javascript
var idType = Countly.get_device_id_type();
if (idType === Countly.DeviceIdType.SDK_GENERATED) {
  // ...do something
}
```

### Changing Device ID

You can change the device ID of a user with set_id method:

**Asynchronous**

```javascript
Countly.q.push(['set_id', "newId"]);
```

**Synchronous**

```javascript
Countly.set_id("newId");
```

This method's effect on the server will be different according to the type of the current ID stored in the SDK at the time you call it:

- If current stored ID is `SDK_GENERATED` then in the server all the information recorded for that device ID will be merged to the new ID you provide and old user with the `SDK_GENERATED` ID will be erased.
- If the current stored ID is `DEVELOPER_SUPPLIED` or `TEMPORARY_ID` then in the server it will also create a new user with this new ID if it does not exist. An ID given in the page URL with `cly_device_id` counts as `DEVELOPER_SUPPLIED` here.

> [!NOTE]
> If you need a more complicated logic then you will need to use this method mentioned [here](../web-analytics-javascript.md#extended-device-id-management) instead.

NOTE: The call will reject invalid device ID values. A valid value is not null, not undefined, of type string and is not an empty string.

### Temporary Device ID (Offline mode)

Some cases do exist when you would like the SDK to collect data but not send it to the server until a certain point. Additionally, this mode allows you to delay providing the device_id property until a later time.

E.g. if you would like to track your users with a custom device_id, such as with your internal customer ID, and you may only receive that value as soon as the user logs in. Yet, you would also like to track what the user did before logging in.

Using offline mode within this context allows you to omit the user merging and server overhead that comes with it, including any possibly skewed aggregation data.

> [!WARNING]
> If offline mode is entered and consent was enabled, all previously given consent will be removed. This means that all features will cease to function until new consent has been given again. Therefore after entering the offline mode, you should reestablish consent again.

To launch the SDK in offline mode, simply provide the offline_mode config value as true. At this point you may omit providing the device_id value if you would like.

**Asynchronous**

```javascript
Countly.debug = false;
Countly.app_key = "YOUR_APP_KEY";
Countly.url = "https://try.count.ly";
Countly.offline_mode = true;

Countly.init();
```

**Synchronous**

```javascript
Countly.init({
  debug:false,
  app_key:"YOUR_APP_KEY",
  url: "https://try.count.ly",
  offline_mode: true
});
```

Or you can enable offline mode at any point later in the SDK.

**Asynchronous**

```javascript
Countly.q.push(['enable_offline_mode']);
```

**Synchronous**

```javascript
Countly.enable_offline_mode();
```

If you would like to disable offline mode and optionally provide the device_id at a later time, you may do so by adhering to the following:

**Asynchronous**

```javascript
Countly.q.push(['disable_offline_mode', device_id]);
```

**Synchronous**

```javascript
Countly.disable_offline_mode(device_id);
```

The requests recorded in offline mode wait in the browser's local storage. Once offline mode ends, they are sent with the real device ID. This also happens when a later page, in the same tab or in another one, starts with a real device ID.

### Device ID Generation

By default Countly generates and assigns a random device ID (UUID) to each device that visits your website. This ID is saved at the localstorage of the browser. Assuming the localstorage is not cleared, this device will be recognized with this stored ID from now on.

Limitations to this method:

- Multiple users using the same device would be seen as a single user
- When a user reaches to your website from multiple devices or browsers in incognito mode then all devices would be seen as separate users

If these scenarios are an issue of concern to you, you can mitigate them with various device management strategies like:

- Adding a login/authentication page and assigning device ID there
- Entering the offline mode (mentioned above) until you identify the user and assigning the ID then

You can also provide an ID during init to prevent the SDK from generating a random ID:

```javascript
// adding device ID here will prevent the generation of a random ID
Countly.init({
  app_key:"YOUR_APP_KEY",
  url: "https://your.server",
  device_id:"yourDeviceID",
});
```

A `device_id` given as `null` or as an empty string counts as not given, so the SDK generates an ID.

You can also provide an ID in the search query of the link that opens your site. If you use the param `cly_device_id` its value will be set as the device ID instead of generating a random one. Percent-encode the value in the link, for example with `encodeURIComponent`: the SDK decodes it, so `john%40mail.com` becomes `john@mail.com`.

```javascript
// you can assign a device ID to a user through a link that you have provided to them by adding cly_device_id to your url query
yoursite.com + ?cly_device_id=yourDeviceID
```

If you want to erase the previously stored device ID from the storage you can set clear_stored_id flag to true at the init config:

```javascript
// this will erase the stored device ID from the local storage every time the Countly is initialized
Countly.init({
  app_key:"YOUR_APP_KEY",
  url: "https://try.count.ly",
  clear_stored_id: true,
});
```

> [!NOTE]
> **Device ID Priority**
>
> If you have used multiple methods to set a device ID for your users during your first init, Countly would fall back to the device ID priority hierarchy to assign the correct ID for your user. This hierarchy is as follows:
>
> URL set ID > Developer set ID > Temp ID (offline mode) > SDK generated ID
