---
title: "A Deeper Look at SDK Concepts > There Is No SDK That I Can Integrate for My Use Case. What Are the Options?"
id: 9290669873305
url: https://support.countly.com/hc/en-us/articles/9290669873305-A-Deeper-Look-at-SDK-Concepts
section: "Advanced"
edited_at: 2026-11-30T13:15:48Z
page: ../a-deeper-look-at-sdk-concepts.md
---

## There Is No SDK That I Can Integrate for My Use Case. What Are the Options?

Countly SDKs provide you with many options to track your users with the least amount of code in a way that fits your use case. Behind the scene, the SDK would do various tasks to gather information, reshape this information in a way the Countly servers can understand, and prevent the possibility of data loss as much as possible. With the help of the SDKs, you only need to write a single line of code while the SDK does hundreds of lines of work behind the hood. However, the core principles behind these operations are simple even though they are tedious. So if you come across a situation where you can not integrate a Countly SDK into your project, you can still be able to track your users and inform that information to your Countly instance as long as you can send API calls following the core rules and structures that is shared among all Countly SDKs.

To be able to track your users manually and to share this information you have gathered with your Countly instance you will need to know three things:

1. What information is the server looking for?
2. What API endpoint should you use?
3. How should you structure your requests?

As long as you have the answers to these questions, you can track your users and gather information in any way you want as long as you form and send correct requests to your Countly server. Documentations that would be useful to find the answers to these questions are the [Countly glossary](https://support.countly.com/hc/en-us/articles/900005345483) to understand the Countly terminology, the [API documentation](https://api.count.ly/api/core/bulk/ingestion) to see the endpoints and the data structure, the [SDK Development Guide](https://support.countly.com/hc/en-us/articles/360037753291) to see the scope of the endpoints, and the specific documentation of the [SDK](https://support.countly.com/hc/en-us/sections/360007310512) of your platform to see the capabilities and the features.
