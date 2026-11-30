---
title: "SDK Development Guide > Other Features > Backoff Mechanism"
id: 360037753291
url: https://support.countly.com/hc/en-us/articles/360037753291-SDK-Development-Guide
section: "Advanced"
edited_at: 2026-11-30T13:40:31Z
page: ../../sdk-development-guide.md
---

### Backoff Mechanism

The SDK uses a backoff mechanism to pause sending queued requests for a while when the server answers slowly, so that a struggling server gets time to recover instead of receiving more load.

- [Feature Documentation](https://support.countly.com/hc/en-us/articles/9290669873305#h_05JJ9EJ330VBFVZRZEWZYSZT30)

#### Exposed Methods

**Config Methods**

```text
CountlyConfig.disableBackoffMechanism()
```

#### Implementation Details

The backoff mechanism should be applied where the SDK sends the request queue.

It is checked after every request that succeeded, once that request has been removed from the queue. It uses a 3-stage check to determine whether to initiate backoff:

1. **Response Time Check**: the time from sending the request until its whole response arrived is greater than or equal to the accepted timeout (default: 10 seconds). This is the full round trip, including the time the server takes to answer, not only the time to open the connection.
2. **Queue Load Check**: the number of requests still in the queue is less than or equal to the accepted share of the maximum request queue size (default: 50%). A fuller queue means the SDK is behind, so it keeps sending.
3. **Request Age Check**: the request that just succeeded was created no longer ago than the accepted request age (default: 24 hours), measured from its `timestamp` parameter, which is in milliseconds. An older request means the SDK is catching up on a backlog, so it keeps sending.

If all conditions are met, the SDK enters backoff mode and pauses sending queued requests for a defined duration (default: 60 seconds). After that duration, the SDK starts sending the queue again right away.

The current request is still processed and removed from the queue, since a response was received.

While the pause lasts:

- The SDK keeps recording. Events and other data are still recorded and queued; only sending waits.
- Calls that ask the SDK to send the stored requests also wait for the pause to end. Closing by sending is the exception (see Closing the SDK): its last send, like a server SDK's call that waits until the queue is sent before the process ends, goes out right away, so that closing is not delayed.
- The pause is kept only in memory. When the app or the process starts again, sending starts normally.

**Note**: Immediate requests are not subject to the Backoff Mechanism. These are the requests the SDK sends directly instead of through the queue, for example remote config downloads, feedback widget lists, content, and the SDK Behavior Settings fetch.

The backoff mechanism only reacts to slow answers that succeeded. A failed request (a network error, or an answer that is not a success) follows the retry cool-down described in SDK Storage and Requests. It doesn't start a backoff and isn't counted as one.

These parameters are configurable via the SDK Behavior settings for the Backoff Mechanism:

- `bom`: Enable/disable the backoff mechanism (default: true)
- `bom_at`: Accepted timeout in seconds (default: 10)
- `bom_rqp`: Accepted request queue percentage, as a fraction above 0 and at most 1 (default: 0.5). The dashboard shows it as a percentage, for example 50%, and the server sends it as a fraction.
- `bom_ra`: Accepted request age in hours (default: 24)
- `bom_d`: Backoff duration in seconds (default: 60)

`bom_at`, `bom_ra` and `bom_d` are whole numbers of at least 1. A value that is out of range or of the wrong type is ignored with a warning, as if the server had not sent it (see SDK Behavior Settings). In the dashboard, operators can pick a preset (Default, Aggressive, Relaxed) or set the values one by one.

**The developer's choice and the server's setting:** `disableBackoffMechanism()` turns the mechanism off from the start of init, before any server settings have arrived. When the server's settings contain `bom`, that value wins in both directions: `true` turns the mechanism on even if the developer turned it off, and `false` turns it off. When the server's settings don't contain `bom`, the developer's choice applies.

- [SDK Behavior Settings](https://support.countly.com/hc/en-us/articles/9290669873305#h_05JJ9EJ330VBFVZRZEWZYSZT30)

To observe SDK health and how the backoff mechanism is doing, two health check parameters are sent for the backoff mechanism:

- `bom`: how many times a backoff started (each time is one pause)
- `cbom`: the longest series of backoffs that followed each other, with no request in between that was answered in time

Both counters are kept across restarts. Once a health check has been delivered, the amount it reported is subtracted from `bom`, and `cbom` goes back to 0 if it still holds the reported value. Backoffs counted while the health check was on its way are kept for the next one. For more information about SDK Health Checks see [here](../../sdk-development-guide.md#health-checks).

For config method **disableBackoffMechanism**

```text
CountlyConfig.disableBackoffMechanism()
```

**Logic:** Disables the backoff mechanism

- After disabling, the mechanism must not work, unless the server's SDK Behavior Settings turn it on with "bom".
- It applies from the start of init, also before any server settings have been received.
