---
title: "Web analytics (JavaScript) (23.2.X) > Application Performance Monitoring"
id: 21184260797721
url: https://support.countly.com/hc/en-us/articles/21184260797721-Web-analytics-JavaScript-23-2-X
section: "SDK Archive"
edited_at: 2026-11-03T19:15:44Z
page: ../web-analytics-javascript-23-2-x.md
---

## Application Performance Monitoring

If you want to record some performance metrics regarding your website there are 2 ways to report these performance traces. One way is to construct and report them manually. The other is using a plugin that will utilize BoomerangJS to collect website's performance data and report it as a performance trace.

You can reach to example implementations of APM from the following links:
[Async Apm Example](https://github.com/Countly/countly-sdk-web/blob/master/examples/mpa/index.html)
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

Whether you are using Countly synchronously or asynchronously, you should always provide the 'duration' key and its value in apm_metrics, otherwise custom traces won't be recorded.

### Automatic Performance Monitoring

Automatic trace reporting has two different implementation depending on if you are using Countly synchronously or asynchronously.

#### Asynchronous Implementation

To automatically report traces you will need to control the loading sequence of Countly script and the boomerang.js related scripts as boomerang.js depends on Countly to be initialized first. So instead of defining the scripts at the head tag seperately you should use the code snippet provided below, first thing inside your Countly init script:

```javascript
syncScripts();
function syncScripts() {
    // please provide the correct path to these files according to your project structure
    var scripts = ['../plugin/boomerang/boomerang.min.js', '../plugin/boomerang/countly_boomerang.js'];
    var i = 0;
    function loopScriptList(scripts) {
        recursiveScriptMaker(scripts[i], function() {
            i++;
            if(i < scripts.length) {
                loopScriptList(scripts);
            }
        });
    }
    loopScriptList(scripts);
}
function recursiveScriptMaker(source, callback ) {
    var script = document.createElement('script');
    script.onload = function() {
        console.log('Successfully loaded the source: ' + source)
        callback();
    }
    script.src = source;
    document.getElementsByTagName('head')[0].appendChild(script);
}
```

After that, you need to call a method to start reporting 'loading' and 'network' traces automatically. This method accepts boomerang initialization config ([more information on BoomerangJS](http://akamai.github.io/boomerang/BOOMR.html)) as a parameter, so if you are familiar with it, you can modify it on your own depending on your needs (you can find the used files [here](https://github.com/Countly/countly-sdk-web/tree/master/plugin/boomerang)). In case you are not, you may follow this pattern:

```javascript
//automatically report traces
Countly.q.push(["track_performance", {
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
}]);
```

#### Synchronous Implementation

To automatically report traces you will need to include 2 additional files in your project similar to async implementation but here you add them directly after declaring the Countly script like this:

```xml
<script type='text/javascript' src='../plugin/boomerang/countly_boomerang.js'></script>
<script type='text/javascript' src="../plugin/boomerang/boomerang.min.js"></script>
```

After that, you would call a method to start reporting 'loading' and 'network' traces automatically. An example pattern inside your Countly init script would be like this:

```javascript
//automatically report traces
Countly.track_performance({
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
});
```
