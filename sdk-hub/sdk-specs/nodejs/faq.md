---
title: "NodeJS > FAQ"
id: 360037442892
url: https://support.countly.com/hc/en-us/articles/360037442892-NodeJS
section: "SDK Specs"
edited_at: 2026-11-30T13:08:58Z
page: ../nodejs.md
---

## FAQ

### Where Does the SDK Store the Data?

In a `.countly-storage` folder in your app's working directory, unless you set `storage_path`, use the memory storage type, or provide your own storage methods. The SDK Data Storage section above describes the details.

### What Information is Collected by the SDK?

The data that SDKs gather to carry out their tasks and implement the necessary functionalities is mentioned [here](https://support.countly.com/hc/en-us/articles/9290669873305#h_01HJ5MD0WB97PA9Z04NG2G0AKC)

At start, the SDK also sends an SDK behavior settings request and a health check. Both carry the app key, the device ID and its type, the SDK name and version, the app version, and the time of the request. The health check also carries the SDK's own error and warning counts, and the status code and answer of the last request the server refused.
