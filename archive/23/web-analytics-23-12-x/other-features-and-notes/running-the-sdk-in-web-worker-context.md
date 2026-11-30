---
title: "Web analytics (23.12.X) > Other Features and Notes > Running the SDK in Web Worker Context"
id: 31592459504537
url: https://support.countly.com/hc/en-us/articles/31592459504537-Web-analytics-23-12-X
section: "SDK Archive"
edited_at: 2026-11-03T19:15:39Z
page: ../../web-analytics-23-12-x.md
---

### Running the SDK in Web Worker Context

SDK can be used in a dedicated Worker if needed. Currently Module Workers are not supported so instead the SDK should be imported by `importScripts` method. It would look something like this:

```javascript
// Path or URL
importScripts("../path/to/countly.js");
```

After importing the Countly script in your worker, you can call the Countly methods as usual. However, Countly in Web Workers has limited availability. Currently only the manual tracking methods are supported. Moreover the SDK would not use persistent storage by default. But now it extends its storage methods with which you can provide your own storage logic to make things persistent.

A sample worker (let's say 'worker.js') could look like this:

```javascript
importScripts("../path/to/countly.js"); // CDN is possible

const STORE={}; // in-memory storage for worker

Countly.init({
    app_key: "YOUR_APP_KEY",
    url: "https://your.domain.countly",
    debug: true,
    storage: {
        // getItem will recieve a string key param with which it should return the item under it
        getItem: function (key) {
            return STORE[key];
        },
        // setItem will recieve two params, a string key and a value of any type, then it should store the value under the key
        setItem: function (key, value) {
            STORE[key] = value;
        },
        // removeItem will recieve a string key with which it should erase the key and any data under that key
        removeItem: function (key) {
            delete STORE[key];
        }
    }
});

onmessage = function (e) {
    console.log(`Worker: Message received from main script:[${JSON.stringify(e.data)}]`);

    // Get an process messages to worker
    const data = e.data.data; const type = e.data.type;

    if (type === "event") { // you can send an event
        Countly.add_event(data);
    } else if (type === "view") { // you can record a view
        Countly.track_pageview(data);
    } else if (type === "session") { // you can manually control sessions
        if (data === "begin_session") {
            Countly.begin_session();
            return;
        }
        Countly.end_session(null, true);
    }
}
```

In your website, an example communication can happen like this with the worker:

```javascript
// create a worker
const myWorker = new Worker("worker.js");

// send messages to the Worker
function clickEvent() { // send event
    myWorker.postMessage({ type: "event", data: myEvent });
}
function recordView() { // track views
    myWorker.postMessage({ type: "view", data: "home_page" });
}
function beginSession() { // start a session
    myWorker.postMessage({ type: "session", data: "begin_session" });
}
function endSession() { // end a session
    myWorker.postMessage({ type: "session", data: "end_session" });
}
```
