---
title: "Java (23.8) > Sessions"
id: 25060385136921
url: https://support.countly.com/hc/en-us/articles/25060385136921-Java-23-8
section: "SDK Archive"
edited_at: 2023-11-10T11:54:16Z
page: ../java-23-8.md
---

## Sessions

### Manual Sessions

Session in Countly is a single app launch or several app launches if the time between them is less than 30 seconds (by default). Of course, you can override this behavior.

`Session` lifecycle methods include:

- `session.begin()` must be called when you want to send begin session request to the server. This request contains all device metrics: device, model, carrier, etc.
- `session.update()` can be called to send a session duration update to the server along with any events, user properties, and any other data types supported by Countly SDK. Called each Config.sendUpdateEachSeconds seconds in auto session mode.
- `session.end()` must be called to mark the end of the session. All the data recorded since the last `session.update()` or since `session.begin()` in case no updates have been sent yet, is sent in this request as well.
