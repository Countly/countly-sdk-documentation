---
title: "Java (23.10) > FAQ"
id: 28213661170073
url: https://support.countly.com/hc/en-us/articles/28213661170073-Java-23-10
section: "SDK Archive"
edited_at: 2026-11-03T19:15:41Z
page: ../java-23-10.md
---

## FAQ

### Where Does the SDK Store the Data?

The Countly Java SDK stores data in a directory/file structure. All SDK-related files are stored inside the directory given with **sdkStorageRootDirectory** parameter to the Config class during init. The SDK creates files for sessions, users, event queues, requests, crashes, and JSON storage to keep the device ID, migration version, etc.

### What Information Is Collected by the SDK?

The data that SDKs gather to carry out their tasks and implement the necessary functionalities is mentioned in the following description. It is saved locally before any of it is transferred to the server.

When sending any requests to the server, the followings are sent in addition of the main data:

- Timestamp of when the request is created as 'timestamp'
- Current hour as 'hour'
- Current day of week as 'dow'
- Current timezone as 'tz'
- SDK version as 'sdk_version'
- SDK name as 'sdk_name'
- App version as 'av' if exists
- Remaining requests in the queue as 'rr'

If sessions are used then it would record the session start time, end time and duration

If sessions are used then also device metrics are collected which contains:

- Device name as '_device'
- OS name as '_os'
- OS version as '_os_version'
- Screen resolution as '_resolution'
- Locale as '_locale'
- App version as '_app_version'

If feedback widgets are used, it will collect the users input and time of the widgets completion

When events are recorded, the time of when the event is recorded, will be collected

If the consent feature is used, the SDK will collect and send what consent has been given to the SDK or removed from the SDK

If crash tracking is enabled, it will collect the following information at the time of the crash:

- Device name as '_device'
- OS name as '_os'
- OS version as '_os_version'
- Screen resolution as '_resolution'
- App version as '_app_version'
- Device manufacturer as '_manufacture'
- CPU name as '_cpu'
- OpenGL versin as '_opengl'
- Ram available as '_ram_current'
- Ram total as '_ram_total'
- Available disk space as '_disk_current'
- Total disk space as '_disk_total'
- Battery level as '_bat'
- Device running time as '_run'
- Device orientation as '_orientation'
- If network connection as '_online'
- If device is muted as '_muted'
- Error stack trace as '_error'
- Name of error as '_name'
- Whether or not is error fatal as '_nonfatal'

Any other information like data in custom events, location, user profile information or other manual requests depends on what the developer decides to provide and is not collected by the SDK itself.
