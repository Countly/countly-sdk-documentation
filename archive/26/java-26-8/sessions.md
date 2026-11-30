---
title: "Java (26.8) > Sessions"
id: 32219264374812
url: https://support.countly.com/hc/en-us/articles/32219264374812-Java-26-8
section: "SDK Archive"
edited_at: 2026-11-30T13:34:18Z
page: ../java-26-8.md
---

## Sessions

Session tracking is a tool to track the specific time period that the end user is using the application. It is a timeframe with a start and end.

### Manual Sessions

Session tracking does not happen automatically. It has to be started. After that the elapsed session duration will be sent every 60 seconds.

`Session` lifecycle methods include:

- `session.begin()` must be called when you want to send begin session request to the server. This request contains all device metrics: device, model, carrier, etc.
- `session.update()` can be called to send a session duration update to the server along with any events, user properties, and any other data types supported by Countly SDK. Called each Config.sendUpdateEachSeconds seconds automatically. It can also be called more often manually.
- `session.end()` must be called to mark the end of the session. All the data recorded since the last `session.update()` or since `session.begin()` in case no updates have been sent yet, is sent in this request as well.
