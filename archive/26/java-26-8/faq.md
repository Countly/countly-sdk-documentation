---
title: "Java (26.8) > FAQ"
id: 32219264374812
url: https://support.countly.com/hc/en-us/articles/32219264374812-Java-26-8
section: "SDK Archive"
edited_at: 2026-11-30T13:34:18Z
page: ../java-26-8.md
---

## FAQ

### Where Does the SDK Store the Data?

The Countly Java SDK stores data in a directory/file structure. All SDK-related files are stored inside the directory given with **sdkStorageRootDirectory** parameter to the Config class during init. The SDK creates files for sessions, users, event queues, requests, crashes, and JSON storage to keep the device ID, migration version, etc.

### What Information Is Collected by the SDK?

The data that SDKs gather to carry out their tasks and implement the necessary functionalities is mentioned in [here](https://support.count.ly/hc/en-us/articles/9290669873305-A-deeper-look-at-SDK-concepts#h_01HJ5MD0WB97PA9Z04NG2G0AKC). It is saved locally before any of it is transferred to the server.
