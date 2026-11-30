---
title: "SDK Development Guide > Other Features > Connection Test"
id: 360037753291
url: https://support.countly.com/hc/en-us/articles/360037753291-SDK-Development-Guide
section: "Advanced"
edited_at: 2026-11-30T13:40:31Z
page: ../../sdk-development-guide.md
---

### Connection Test

A connection test lets a Countly operator check which parts of the Countly server one user's device can reach. Firewalls, proxies, content blockers and CDN rules sometimes block single paths, so that sessions arrive while feedback widgets or content never load. The operator arms the test for a user in the dashboard; the SDK on that user's device runs it once and reports what it found. Like the health check, it is a diagnostic: it needs no consent, and its probes carry no app data.

#### Arming

- The operator arms a test for one user. The server keeps it armed for 1 hour, and while it is armed, it adds the top-level key `ct` to that user's SDK Behavior Settings answers, next to "c", "v" and "t".
- The SDK reads "ct" only from a live answer and never stores it (see [SDK Behavior Settings](../../sdk-development-guide.md#sdk-behavior-settings)). A value of 1, or true, arms the test; 0, false, an empty value or a missing key don't.
- Each delivery runs the test at most once. While a test is running, another delivery is ignored.

#### When the Test Runs

- Right after the behavior settings answer that delivered "ct", on a background thread. It never blocks the app.
- Not while the server's settings turn networking or tracking off: the probes would go around the operator's own switch, and the report could not be queued.
- Not while the app is in the background, where network requests stall. The SDK waits until the app is in the foreground. If the app goes to the background during the test, the SDK drops the results and runs the test again once the app is back.
- For the user it was armed for: the report goes out under the device ID and type that the delivering fetch used. If that user was merged into another one since, the SDK drops the test, because under the merged ID the server rejects the report, and under the old ID it would create that user again.
- Not in offline mode, where no behavior settings are fetched, and not in backend mode.
- Halting the SDK drops a running test and its report.

#### Probes

The test checks a fixed list of rows, in this order. Each row stands for a feature and lists the paths that feature uses:

```text
Row               Paths                                                 2xx required
core              /o/ping                                               yes
core-write        /i                                                    no
sc                no probe: the behavior settings fetch that delivered "ct"
rc                /o/sdk with method=rc                                 no
ab                /o/sdk with method=ab_fetch_variants                  no
feedback          /o/sdk with method=feedback                           no
feedback-widget   /o/surveys/nps/widget, /o/surveys/survey/widget,      no
                  /o/feedback/widget
feedback-submit   /i/feedback/inputs                                    no
content           /o/sdk/content                                        no
feedback-page     /feedback/nps, /feedback/survey, /feedback/rating     no
feedback-assets   /surveys/images/ct-probe.png,                         yes
                  /star-rating/images/ct-probe.png
content-page      /_external/content/                                   no
```

How a probe is sent:

- **API rows** (core to content) are POST requests, like the SDK's own requests (see Using GET or POST). They carry no app data: only the method parameter where the row names one, and `ct=1`. Without an app key and device ID, the server answers without doing any work, and a 4xx answer shows that the request reached Countly.
- **Page and file rows** (feedback-page, feedback-assets, content-page) are GET requests, because they check what a web view loads, and a web view loads pages and files with GET.
- Every probe goes to the server URL in use, with the SDK's custom headers and its certificate or public key pinning, like the SDK's own requests. The SDK doesn't use a cache or cookies for probes and doesn't follow redirects.
- A probe waits at most 10 seconds. The whole test may take the number of probes times 10 seconds, plus 30 seconds. Rows that were not reached in that time are reported as not run.

How a probe is graded:

- No answer: not reached, with the reason "timeout" or "transport error".
- A 2xx status: reached.
- A 3xx status: not reached, with the reason "redirected". Redirects are not followed, so that a captive portal or a login page is not taken for the server.
- A 4xx status other than 403: reached, because Countly itself answered, except in rows that require a 2xx status.
- Any other status: not reached, with the reason "HTTP" and the status, for example "HTTP 403".

A row is reached only when all its paths are. It reports the status and reason of its first failing path (otherwise the status of its first path), the latency summed over its paths, and the number of paths when there is more than one. The "sc" row reports the fetch that delivered "ct": reached, status 200, and the fetch's full round trip as its latency.

**Browser SDKs:** the paths of the page and file rows send no CORS headers, so a browser can't read their answers. The SDK first tries a normal request, then an opaque one ("no-cors"). An opaque answer counts as reached, with the reason "opaque", to show that its status could not be read. Where the environment can't make these requests, the row is reported as skipped: `{"f": "content-page", "sk": "unsupported"}`.

#### Report

When the test is done, the SDK queues one request to `/i` with the base request parameters and the `ct_results` parameter. It goes through the request queue, so that it is not lost when the device goes offline.

```text
ct_results={
  "ts": 1762300000000,                       // when the report was made, in ms
  "sdk": {"name": "java-native-android", "version": "26.8.0"},
  "results": [
    {"f": "core", "ok": true, "st": 200, "ms": 84},
    {"f": "sc", "ok": true, "st": 200, "ms": 130},
    {"f": "feedback-widget", "ok": false, "st": 403, "ms": 210, "e": "HTTP 403", "n": 3},
    {"f": "content-page", "sk": "unsupported"}
  ]
}

f  - row name          ok - reached or not       st - HTTP status, 0 when none
ms - latency in ms     e  - reason, when there is one
n  - number of paths, when more than one         sk - why the row was skipped
```

- A report has at most 32 rows and 8 KB of text, and a reason has at most 256 characters.
- When the report is too long, the SDK first drops the reasons, except "opaque", which is not a detail but tells how certain the row is. Then it drops rows from the end.
- The server accepts the report while the user's test is armed and for 2 hours after it expired, stores it for the operator, and ends the test.

SDKs that wrap a native SDK leave the test to the native SDK.
