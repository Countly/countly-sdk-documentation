---
title: "Java (24.1) > FAQ"
id: 30154812116508
url: https://support.countly.com/hc/en-us/articles/30154812116508-Java-24-1
section: "SDK Archive"
edited_at: 2026-11-03T19:15:25Z
page: ../java-24-1.md
---

## FAQ

### Where Does the SDK Store the Data?

The Countly Java SDK stores data in a directory/file structure. All SDK-related files are stored inside the directory given with **sdkStorageRootDirectory** parameter to the Config class during init. The SDK creates files for sessions, users, event queues, requests, crashes, and JSON storage to keep the device ID, migration version, etc.

### What Information Is Collected by the SDK?

The data that SDKs gather to carry out their tasks and implement the necessary functionalities is mentioned in [here](https://support.count.ly/hc/en-us/articles/9290669873305-A-deeper-look-at-SDK-concepts#h_01HJ5MD0WB97PA9Z04NG2G0AKC). It is saved locally before any of it is transferred to the server.
