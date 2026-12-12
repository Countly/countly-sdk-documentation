---
title: "Web analytics (JavaScript) > Crash Reporting"
id: 360037441932
url: https://support.countly.com/hc/en-us/articles/360037441932-Web-analytics-JavaScript
section: "SDK Specs"
edited_at: 2026-12-03T06:39:45Z
page: ../web-analytics-javascript.md
---

## Crash Reporting

To automatically capture and report **unhandled** JavaScript errors on your website (You can add more information to error reports by providing an object with key/value pairs):

**Asynchronous**

```javascript
Countly.q.push(['track_errors', {
  "your_extra_info_key": your_info
}])
```

**Synchronous**

```javascript
Countly.track_errors({
  "your_extra_info_key": your_info
})
```

You can also report **handled** exceptions to the server. Optionally you can provide extra information (an object) with the report (or use the ones provided with the **track_errors** method as default ones).

**Asynchronous**

```javascript
try{
  //do something here
}
catch(ex){
  //report error to Countly
  Countly.q.push(['log_error', ex, extra_info]);
}
```

**Synchronous**

```javascript
try{
  //do something here
}
catch(ex){
  //report error to Countly
  Countly.log_error(ex, extra_info);
}
```

You can leave breadcrumbs throughout the code on different user actions. These breadcrumbs will then be combined in a single log and reported to the server as well.

**Asynchronous**

```javascript
Countly.q.push(['add_log', "user clicked button a"]);
```

**Synchronous**

```javascript
Countly.add_log("user clicked button a");
```

### Crash Filtering

You can omit or modify crash reports that SDK generates by crash filtering feature. You can provide a callback function which SDK can call when a crash report it prepared. Then you can modify or omit the crash according to the information present.

**Asynchronous**

```javascript
// before init
Countly.crash_filter_callback = function (crashObject) {
      console.log("Crash object:", crashObject);
      // modify, omit or return directly
      return crashObject;
};
```

**Synchronous**

```javascript
Countly.init({
      app_key: "YOUR_APP_KEY",
      url: "https://yourdomain.com",
      crash_filter_callback: function (crashObject) {
        console.log("Crash object:", crashObject);
        // modify, omit or return directly
        return crashObject;
      }
});
```

The `crashObject` will include some of these [metric](https://support.countly.com/hc/en-us/articles/9290669873305-A-Deeper-Look-at-SDK-Concepts#h_01HJ5V4WX0XFP7FC8ETDC3B96M) and [data](https://support.countly.com/hc/en-us/articles/9290669873305-A-Deeper-Look-at-SDK-Concepts#h_01HJ5WD48B7TVTNP7TFY0646MK) info. Most important parameter is `_error`, which you can check for string values you are looking for. If you want to prevent sending a crash just return `null` from the callback. If you want to send the report as is then you can just directly return it. And finally you can remove/obfuscate sensitive information and return the modified crash object in the callback. SDK will send the returned object to the server.

### Symbolication

> [!WARNING]
> Crash symbolication is available for [Enterprise Edition](https://count.ly/enterprise-edition) users.

If the js files you serve are minified, transpiled or otherwise processed from your source files, you can use symbolication. With symbolication, your stacktraces will correctly point to the lines on the source files, which will help your developers debug crashes and errors. Here's an example:

**Obfuscated**

```javascript
Error: Error at depth 3
  at cause_error (http://127.0.0.1:5501/examples/symbolication/dist/main.js:5657:13)
  at multiply (http://127.0.0.1:5501/examples/symbolication/dist/main.js:5651:3)
  at saveRecords (http://127.0.0.1:5501/examples/symbolication/dist/main.js:5648:3)
  at initializeCoreFunctions (http://127.0.0.1:5501/examples/symbolication/dist/main.js:5645:3)
  at save (http://127.0.0.1:5501/examples/symbolication/dist/main.js:5642:3)
  at removeHashes (http://127.0.0.1:5501/examples/symbolication/dist/main.js:5639:3)
  at calculateParams (http://127.0.0.1:5501/examples/symbolication/dist/main.js:5636:3)
  at addRecords (http://127.0.0.1:5501/examples/symbolication/dist/main.js:5633:3)
  at HTMLButtonElement.unhandled_error (http://127.0.0.1:5501/examples/symbolication/dist/main.js:5675:5)
```

**De-obfuscated**

```javascript
Error: Error at depth 3
  at src/index.js:66:12
  at cause_error (src/index.js:59:2)
  at multiply (src/index.js:56:2)
  at saveRecords (src/index.js:53:2)
  at initializeCoreFunctions (src/index.js:50:2)
  at save (src/index.js:47:2)
  at removeHashes (src/index.js:44:2)
  at calculateParams (src/index.js:41:2)
  at addRecords (src/index.js:87:6)
```

When using any build tool you will need to choose an option that generates the source map as a separate file and not inline with the final js file ([devtool](https://webpack.js.org/configuration/devtool/) option for webpack for example). If you set it up correctly your builds will produce a source map file ending in `.map`, which is the source map file you will upload to your Countly server.

To start Symbolicating your errors you just need to upload your source map file to your Countly instance via the side menu Crashes > Manage Symbols. In this view, the source map files you have uploaded are listed. To upload one, you click the "Add Debug Symbol File", fill the symbol type and app version fields accordingly and upload your `.map` file. With your source map file uploaded, you can Symbolicate the crash reports for that app version on Countly. For more information, see [Crash Symbolication](https://support.countly.com/hc/en-us/articles/21316747100953) (Countly 26.01 and earlier) [Crash Symbolication](https://support.countly.com/hc/en-us/articles/30337636385180) (Countly 27.0 and later) documentation.
