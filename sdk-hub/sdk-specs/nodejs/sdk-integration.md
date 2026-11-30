---
title: "NodeJS > SDK Integration"
id: 360037442892
url: https://support.countly.com/hc/en-us/articles/360037442892-NodeJS
section: "SDK Specs"
edited_at: 2026-11-30T13:08:58Z
page: ../nodejs.md
---

## SDK Integration

### Minimal Setup

Wherever you want to integrate Countly NodeJS SDK, you should import 'countly-sdk-nodejs' and initialize Countly. Here, you would also need to provide your application key and server URL. Please check [here](https://support.countly.com/hc/en-us/articles/900000908046#h_01HABSX9KX44C9SF48WRPQNCP3) for more information on how to acquire your application key (APP_KEY) and server URL.

Example basic setup would look like this:

```javascript
var Countly = require('countly-sdk-nodejs');

Countly.init({
  app_key: "YOUR-APP-KEY",
  url: "https://your_server_url/"
});
```

> [!NOTE]
> If you are in doubt about the correctness of your Countly SDK integration you can learn about the verification methods from [here](https://support.countly.com/hc/en-us/articles/21273428876700).

### SDK Data Storage

The SDK stores the device ID and the data it has not sent yet, such as requests, events, and SDK behavior settings, as JSON files in a `.countly-storage` folder in your app's working directory. The working directory is the folder your app is started from. Add `.countly-storage/` to your `.gitignore` file.

To store the data in another folder, set `storage_path` during the initialization. A relative path is resolved against the app's working directory:

```javascript
var Countly = require('countly-sdk-nodejs');

Countly.init({
  app_key: "YOUR-APP-KEY",
  url: "https://your_server_url/",
  // by default it is ".countly-storage" in the app's working directory
  storage_path: "/var/lib/my-app/countly"
});
```

> [!WARNING]
> Command line tools that are started from different folders, and apps that run in containers, should set an absolute `storage_path`, for example a folder in the user's home folder or on a mounted volume. Otherwise, each folder or container keeps its own device ID.

If the storage folder is not writable, for example on a read-only file system such as AWS Lambda, the SDK prints a warning, also when logging is off. The device ID and the unsent data then do not survive a restart. Use a writable folder such as `/tmp`, or the memory storage type (`storage_type`). The SDK also prints a warning when two Countly instances in the same process use the same storage folder.

SDK versions up to 24.10.4 stored their data in a `data` folder inside the SDK package, which every reinstall or upgrade of the package deleted. They also resolved a relative `storage_path` against the SDK's own folder. At its first start, the SDK moves the data from the old location to the new folder and keeps the old files with a `.migrated` suffix. If the new folder is not writable, the SDK keeps using the old location.

CountlyBulk stores its data in `.countly-storage/bulk/<app_key>`, unless you set `storage_path`.

### Sending Data Before the Process Ends

The SDK sends the recorded data in the background. It keeps your Node.js process running only while it has data to send and the server answers, so a script ends by itself once its data is delivered. Data that cannot be sent yet, for example because the server cannot be reached, stays stored and is sent at the next start.

To send all recorded data right away, call `flush`, for example at the end of a script, a scheduled job, or a serverless function. It returns a promise that resolves with `true` when everything recorded so far is delivered, and with `false` when something is still waiting, for example because the server could not be reached or the time limit passed. The time limit is an optional argument, in seconds:

```javascript
Countly.add_event({ key: "backup_finished" });

// wait at most 5 seconds
Countly.flush(5).then(function(delivered) {
  console.log("Countly data delivered:", delivered);
});
```

In a long-running server, call it in your shutdown handler before `process.exit()`:

```javascript
process.on("SIGTERM", async function() {
  Countly.end_session();
  await Countly.flush(5);
  process.exit(0);
});
```

Instead of using the promise, you can pass a callback as the last argument. It receives the same value.

> [!NOTE]
> Call `flush` when your app ends, not after every recorded item. It sends right away, also right after a failed request and while the SDK pauses sending because the server answered slowly.
