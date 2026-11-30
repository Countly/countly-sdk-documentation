---
title: "A Deeper Look at SDK Concepts > Handling the Device ID in Your Integrations"
id: 9290669873305
url: https://support.countly.com/hc/en-us/articles/9290669873305-A-Deeper-Look-at-SDK-Concepts
section: "Advanced"
edited_at: 2026-11-30T13:15:48Z
page: ../a-deeper-look-at-sdk-concepts.md
---

## Handling the Device ID in Your Integrations

Countly tracks your users through a parameter called the 'device ID.' This is attached to every request that is sent to the Countly server. This ID consists of String characters.

### Interacting With Device ID

#### During Initialization

To check SDK initialization logic and for a quick overview regarding device IDs please have a look [here](https://support.countly.com/hc/en-us/articles/21551709869980-How-SDKs-Work#h_01K01WDBBTDZ1YZ6Q89TQVV6R0).

During initialization, you can:

- **Provide a device ID** - SDK uses your ID instead of generating one
- **Enable temporary ID mode** - Delay data sending until a real ID is provided
- **Use URL parameters** (Web SDK only) - Inject device ID via URL
- **Clear stored device ID** - To act like first init each time (can inflate user count if you don't provide ID)

#### After Initialization

##### Basic Method

Most current SDKs provides a single method called '**setID**' (or its equivalent) for changing device ID after SDK initialization.

Check [quick access documentation](https://support.countly.com/hc/en-us/articles/21655170200220-User-Identification-and-Properties) for checking how you can use this method.

This method will have this logic:

![](https://support.countly.com/hc/article_attachments/22395027226140)

Here merge and non merge indicates:

- **Merge**: Meaning you are just changing the ID (alias, nickname in a way) of the **same user**
- **Non Merge**: You are creating a **new user**

SDK detects if current ID is provided by developer or not by its internal device ID type tracking.

If you are using Consent feature, you should provide consent again after changing device ID.

##### Advanced Method

If you have a unique scenario where you have to choose when to merge and when to not merge while changing device ID you can use another method called 'changeID' (or its equivalent).

Check the [SDK Spec documentation](https://support.countly.com/hc/en-us/sections/22001374296988-SDK-Specs) of the SDK you are using for **Extended Device ID Management** article to learn how you can use this method.

Most Countly SDKs provide calls to see the current device ID and the device ID type. The main types you would like to check for device ID management are to see if the ID was SDK-generated or developer-supplied.

1. **Change device ID** **without** **merging**. That will end the session of the current user, sync all the left data and, when the SDK tracks sessions automatically, start a new session for the new user (device ID). If you call the session methods yourself, start the new user's session yourself (Web SDK 26.8.0+: call `begin_session` after the change). Basically creating a new user.
2. **Change device ID** **with** **merging.** This will change the old device ID into new device ID, and start a new session. This will basically changing the ID of the old user. If this new ID was already being used before, then in server data under the old device ID will be merged into the new ID you provide.

> [!WARNING]
> Merging is useful when you want to migrate from SDK generated IDs to your own user identifier. However it is a costly operation in server so it should not be spammed.

#### Offline / Temporary ID Mode

If this mode is enabled, no data will be sent to the server until a new device ID value is provided while still tracking user data.

After new ID is provided, all stored data so far will be sent to the server and assigned to this user (device ID).

### Implementing Strategies

A quick guide to implementing the strategies mentioned at Strategy Guide.

**Strategy 1: Device-Based Tracking (Default)**

This is how SDK tracks normally. You do not need to change anything.

**Strategy 2: Known User Tracking (after Auth tracking)**

This strategy is only for tracking after a user authenticates:

- Clear stored IDs with init config option
- Provide device ID during SDK init in config
- Make sure you are initializing only after user information is available

**Strategy 3: Known User Tracking (pre and after Auth tracking)**

This strategy starts tracking directly when an application or website open, even before authentication however it refrains from sending this data until user authenticates:

- Start with temporary ID mode with init config option
- When user authenticates change device ID with 'setID' method
- When user logs out enter temporary ID mode again

**Strategy 4:** **Anonymous and Known User Tracking**

With this strategy you will start tracking the user directly without waiting for authentication to send data:

- Clear stored IDs with init config option
- When user authenticates change the device ID with 'setID' method
