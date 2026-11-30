---
title: "SDK Development Guide > SDK Specifics"
id: 360037753291
url: https://support.countly.com/hc/en-us/articles/360037753291-SDK-Development-Guide
section: "Advanced"
edited_at: 2026-11-30T13:40:31Z
page: ../sdk-development-guide.md
---

## SDK Specifics

Some rules apply to one SDK, or to one kind of SDK, because of its language or the way it is delivered. They are collected here.

### C++ SDK

The C++ SDK runs on many systems, from desktops to embedded devices, and can't assume that a network library or a cryptography library is available. It can therefore be built without them, and the app supplies the missing piece through a hook.

#### App-Supplied HTTP Client

```text
Countly::setHTTPClient(client: HTTPClientFunction)
```

```text
HTTPClientFunction: (usePost: bool, path: String, data: String) -> HTTPResponse
HTTPResponse:       { success: bool, data: JSON, status_code: int, body: String }
```

**Logic:** Lets the app send the SDK's requests with its own HTTP client.

- In a build without the SDK's own HTTP client (COUNTLY_USE_CUSTOM_HTTP), the app must set it. Without it, no request can be sent: every attempt fails with an error log, and the requests stay in the queue
- In other builds it is optional. When set, it replaces the built-in client (libcurl, or WinHTTP on Windows)
- The SDK passes the endpoint path ("/i", "/o/sdk"), the encoded request data, and whether to send it as POST, which is always true (see Using GET or POST). The client sends the data to the server URL plus the path, as the body of a POST with "application/x-www-form-urlencoded", and applies the timeouts, proxy and certificate rules the app needs
- The client returns success true only for a 2xx status, with the parsed JSON body in data. The SDK applies its usual checks on top, for example the "result" field of a queued request. The client also fills status_code with the HTTP status, 0 when no answer arrived, and body with the raw answer: the health check reports both for the last request the server refused (see Health Checks), and without them SDK Manager can't show why requests fail
- The SDK calls it from its own thread. It must not call back into the SDK

#### App-Supplied SHA-256

```text
Countly::setSha256(hash: SHA256Function)
```

```text
SHA256Function: (input: String) -> String
```

**Logic:** Lets the app compute the SHA-256 hash that parameter tampering protection needs (see Security and Privacy).

- In a build without the SDK's own cryptography (COUNTLY_USE_CUSTOM_SHA256, for example a build without OpenSSL), the app must set it when a salt is used. Without it, the SDK logs an error and can't compute the checksum, so the server rejects the requests
- The function returns the hash of the whole input as hexadecimal text, 64 characters long
- In other builds, the SDK uses its own implementation and doesn't call it

#### Device ID at Start

```text
Countly::setClearStoredDeviceID(clear: bool)
```

**Logic:** The C++ SDK often runs where the app knows the user at every start, for example on a server or in a tool started for one user. It therefore clears the stored device ID at start by default, as if enableClearStoredDeviceId were set (see Device ID Management).

- By default, start() uses the device ID given before it, or generates a new one. Events that the earlier start left in the database are first sent under that start's device ID
- With setClearStoredDeviceID(false), the stored device ID rule of Device ID Management applies: a device ID stored by an earlier start wins over the one given before start(), which is ignored with a warning
- Builds without SQLite store no device ID, so the setting changes nothing there (see Storage in Device ID Management)

#### Event Heartbeat

A C++ process, for example a server, can end at any moment, and a request costs little there compared with a phone's battery. The C++ SDK therefore moves the pending events into a request on every pass of its update loop, every 3 seconds by default (setUpdateInterval), instead of on the 60-second update timer (see Event Queue in SDK Storage and Requests). Session updates stay on the update timer. A pass with an empty event queue only checks the queue.

#### Native Crash Capture

```text
Countly::setCrashDumpDirectory(path: String)
Countly::enableCrashReporting()
```

**Logic:** All of a C++ app is native code, and the system may have no crash reporter. The C++ SDK therefore reads native crash reports from a directory, and it can bring its own crash handler as a build option, because the handler adds a third-party library (see [Native Crashes](../sdk-development-guide.md#native-crashes)).

- setCrashDumpDirectory names the directory of minidump files ("*.dmp"). At start() the SDK sends each dump as Native Crashes describes. The files can come from the SDK's own handler or from another tool, for example Windows Error Reporting with a DumpFolder in the LocalDumps key of the app's executable (the default folder, %LOCALAPPDATA%\CrashDumps, holds the dumps of every program)
- A dump larger than 10 MB is deleted without being sent, with an error log: such a file is usually a full memory dump, not a minidump. Base64 and URL encoding make the request about 1.4 times larger, and a request that a proxy refuses for its size would stay at the head of the request queue
- The crash report carries the time of the crash from the dump's header
- Before a Linux dump is sent, its command line and environment streams are overwritten with zero bytes, and the SDK's Linux handler replaces the values on the thread stacks that are no pointers, because both can carry secrets
- While the server's "crt" setting is off, the dumps stay in the directory for a later start
- enableCrashReporting installs the crash handler from start() until stop(), in builds with COUNTLY_USE_BREAKPAD (Windows and Linux), while the "crashes" consent is given and "crt" is on. The server's "acr" setting wins over the app's choice. In other builds, start() logs a warning
- On Windows, abort(), pure virtual calls and invalid C runtime parameters give a dump only in code that uses the same C runtime DLL as the SDK. On 64-bit Windows, such a dump starts at the frame that called abort(), not in the SDK's handler
- The handler keeps the crash-time metrics ("_app_version", "_os", "_os_version", "_device", "_resolution") and the breadcrumbs in a memory block that every dump contains. At the next start, these values win over the current ones
- Only the default instance handles native crashes

### Bridge SDKs

A bridge SDK (Flutter, React Native and similar) wraps the native SDKs of the platforms it runs on. Its rules are spread through this guide; in short:

- It sends its own name and version instead of the native SDK's (see SDK Metadata).
- It passes every config option and call it offers on to the native SDK, which does the work: queues, storage, sessions, behavior settings, health checks and the connection test. The bridge doesn't keep a second copy of them.
- It offers the calls that act on the whole SDK and passes them on too: disableHealthCheck, changeServerUrl, changeAppKey, the queue operations, the experimental options and halt.
- Errors of its own language, for example Dart or JavaScript errors, are recorded as crashes through the native SDK, and those it catches as unhandled get "_nonfatal" false (see Crash Reporting).
- Callbacks from the native SDK reach the app in the bridge's own environment, on the thread its platform expects (see Thread Safety).
