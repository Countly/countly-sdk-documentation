---
title: "A Deeper Look at SDK Concepts > Backoff Mechanism"
id: 9290669873305
url: https://support.countly.com/hc/en-us/articles/9290669873305-A-Deeper-Look-at-SDK-Concepts
section: "Advanced"
edited_at: 2026-11-30T13:15:48Z
page: ../a-deeper-look-at-sdk-concepts.md
---

## Backoff Mechanism

To ensure stable communication with the server, the SDK includes a backoff mechanism designed to temporarily pause outgoing requests when the server appears to be under strain or unresponsive.

The SDK automatically triggers the backoff mechanism when **all** of the following conditions are met:

1. **Slow Server Response**
   The response time from the server exceeds an acceptable threshold. (default 10 seconds) (30 seconds is request timeout)
2. **Moderate Queue Size**
   The number of requests currently stored in the queue is less than half of the maximum allowed capacity (default %50). This indicates that the queue is not congested but may grow if not controlled.
3. **Recent Request**
   The request being evaluated is not too old. (default 24 hours)

Once triggered, the SDK temporarily pauses sending new requests for a short period (default 60 seconds). This helps prevent unnecessary retries and reduces the risk of overloading the server when it is not responding in a timely manner. After the backoff period ends, the SDK resumes sending requests automatically if conditions have improved.

This mechanism is enabled by default to help manage server load more gracefully. However, it can be disabled via configuration if needed, depending on your specific use case or infrastructure requirements.
