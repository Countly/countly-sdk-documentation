---
title: "Web analytics (JavaScript) (23.6.X) > Application Performance Monitoring"
id: 26125729715737
url: https://support.countly.com/hc/en-us/articles/26125729715737-Web-analytics-JavaScript-23-6-X
section: "SDK Archive"
edited_at: 2026-11-24T14:45:36Z
page: ../web-analytics-javascript-23-6-x.md
---

## Application Performance Monitoring

If you want to record some performance metrics regarding your website there are 2 ways to report these performance traces. One way is to construct and report them manually. The other is using a plugin that will utilize BoomerangJS to collect website's performance data and report it as a performance trace.

You can reach to example implementations of APM with BoomerangJS from the following links:
[Async Apm Example](https://github.com/Countly/countly-sdk-web/blob/master/examples/example_apm_async.html)
[Sync Apm Example](https://github.com/Countly/countly-sdk-web/blob/master/examples/example_apm.html)

### Custom Traces

To manually report trace you need to construct the trace object and call a method like this:

**Asynchronous**

```javascript
//report custom trace
Countly.q.push(["report_trace",{
    type: "device", //device or network
    name: "test call", //use name to identify trace and group them by
    stz: 1234567890123, //start timestamp in milliseconds
    etz: 1234567890123, //end timestamp in milliseconds
    apm_metrics: {
        duration: 1000 //duration of trace
    }
}]);
```

**Synchronous**

```javascript
//report custom trace
Countly.report_trace({
    type: "device", //device or network
    name: "test call", //use name to identify trace and group them by
    stz: 1234567890123, //start timestamp in milliseconds
    etz: 1234567890123, //end timestamp in milliseconds
    apm_metrics: {
        duration: 1000 //duration of trace
    }
});
```

Whether you are using Countly synchronously or asynchronously, you should always provide the 'duration' key and its value in apm_metrics, otherwise custom traces will not be recorded.

### Automatic Device Traces

Automatic trace reporting has two different implementation depending on if you are using Countly synchronously or asynchronously. Normally we would like Countly script to load first and BoomerangJS related scripts right after.

#### Asynchronous Implementation

To use automatic device traces in your async Countly implementation you will need to set `loadAPMScriptsAsync` flag to `true` in Countly object. This would ensure that the correct script load order is established. You can provide two additional flags to the Countly object. First one is the BoomerangJS script source path as `customSourceBoomerang` and the second is the countly_boomerang script source path as `customSourceCountlyBoomerang`. If not provided the SDK would use the latest CDN scripts as the source:

```javascript
Countly.app_key = "YOUR_APP_KEY";
Countly.url = "YOUR_SERVER_URL";
Countly.loadAPMScriptsAsync = true;
// Countly.customSourceBoomerang = "../somewhere/boomerang.min.js";
// Countly.customSourceCountlyBoomerang = "../somewhere/countly_boomerang.js";
// ...
```

Also, in your Countly init script you need to call a method to start reporting 'loading' and 'network' traces automatically:

```javascript
// enables APM
Countly.q.push(["track_performance"]);
```

This method accepts a BoomerangJS config object ([more information on BoomerangJS](http://akamai.github.io/boomerang/BOOMR.html)) as an optional second parameter. If you are familiar with it, you can modify it on your own depending on your needs (you can find the used files [here](https://github.com/Countly/countly-sdk-web/tree/master/plugin/boomerang)). By default the SDK would use this configuration:

```javascript
{
    //page load timing
    RT:{},
    //required for automated networking traces
    instrument_xhr: true,
    captureXhrRequestResponse: true,
    AutoXHR: {
        alwaysSendXhr: true,
        monitorFetch: true,
        captureXhrRequestResponse: true
    },
    //required for screen freeze traces
    Continuity: {
        enabled: true,
        monitorLongTasks: true,
        monitorPageBusy: true,
        monitorFrameRate: true,
        monitorInteractions: true,
        afterOnload: true
    }
}
```

#### Synchronous Implementation

To automatically report traces you will need to include 2 additional files in your project directly after declaring the Countly script like this with the correct paths according to your project structure:

```html
// Option 1: You can provide local paths
<script type='text/javascript' src="../plugin/boomerang/boomerang.min.js"></script>
<script type='text/javascript' src='../plugin/boomerang/countly_boomerang.js'></script>

// Option 2: Or you can use CDN for path
<script type='text/javascript' src="https://cdn.jsdelivr.net/npm/countly-sdk-web@latest/plugin/boomerang/boomerang.min.js"></script> 
<script type='text/javascript' src="https://cdn.jsdelivr.net/npm/countly-sdk-web@latest/plugin/boomerang/countly_boomerang.js"></script>
```

After that, you would call a method to start reporting 'loading' and 'network' traces automatically. You can optionally provide here a BoomerangJS config object if you are familiar with it as mentioned above at Async implementation. Default usage inside your Countly init script would be like this:

```javascript
//automatically report traces
Countly.track_performance();
```
