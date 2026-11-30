---
title: "Web analytics (JavaScript) (22.02.X) > Application Performance Monitoring"
id: 8911877681945
url: https://support.countly.com/hc/en-us/articles/8911877681945-Web-analytics-JavaScript-22-02-X
section: "SDK Archive"
edited_at: 2026-10-30T20:43:21Z
page: ../web-analytics-javascript-22-02-x.md
---

## Application Performance Monitoring

There are 2 ways to report performance traces. One way is to construct and report them manually. The other is using a plugin that will use boomerang.js to collect data and report it as a performance trace.

### Custom Traces

To manually report trace you need to construct the trace and call a method like this:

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

Whether you are using Countly synchronously or asynchronously, you should always provide the duration key and value in apm_metrics, otherwise custom traces won't be recorded.

### Automatic Performance Monitoring

Automatic trace reporting has two different implementation depending on if you are using Countly synchronously or asynchronously.

#### Asynchronous Implementation

To automatically report traces you will need control the loading sequence of countly and boomerang.js scripts as boomerang.js depends on Countly to be initialized first. So instead of defining the scripts at the head tag you should use the script provided below, first thing inside your Countly init script:

```javascript
syncScripts();
        function syncScripts() {
            var scripts = ['your_countly_source_path', '../plugin/boomerang/boomerang.min.js', '../plugin/boomerang/countly_boomerang.js'];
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

After that, you may call a method to start reporting loading and network traces automatically. This method accepts boomerang initialization config ([more information on boomerang.js](http://akamai.github.io/boomerang/BOOMR.html)) as a parameter, so if you are familiar with it, you can modify it on your own (you can find the used files [here](https://github.com/Countly/countly-sdk-web/tree/master/plugin/boomerang)). In case you are not, you may follow this pattern:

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

To automatically report traces you will need to include 2 additional files in your project:

```xml
<script type='text/javascript' src='../plugin/boomerang/countly_boomerang.js'></script>
<script type='text/javascript' src="../plugin/boomerang/boomerang.min.js"></script>
```

After that, you may call a method to start reporting loading and network traces automatically.An example pattern inside your Countly init script would be:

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
