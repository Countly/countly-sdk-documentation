---
title: "Web analytics (JavaScript) (22.02.X) > Crash Reporting"
id: 8911877681945
url: https://support.countly.com/hc/en-us/articles/8911877681945-Web-analytics-JavaScript-22-02-X
section: "SDK Archive"
edited_at: 2026-10-30T20:43:21Z
page: ../web-analytics-javascript-22-02-x.md
---

## Crash Reporting

Countly also provides a way for tracking JavaScript errors on your websites.

Select the following function to automatically capture and report JavaScript errors on your website:

**Asynchronous**

```javascript
Countly.q.push(['track_errors'])
```

**Synchronous**

```javascript
Countly.track_errors()
```

Additionally, you may add more segments or properties/values to track with error reports by providing an object with a key/values to add to the error reports.

**Asynchronous**

```javascript
Countly.q.push(['track_errors', {
  "facebook_sdk": "2.3",
  "jquery": "1.8"
}])
```

**Synchronous**

```javascript
Countly.track_errors({
  "facebook_sdk": "2.3",
  "jquery": "1.8"
})
```

Apart from automatically reporting unhandled errors, you may also report handled exceptions to the server, so you may figure out how to handle them later on (or if you even need to figure out how to handle them later on). Optionally, you may once again provide the custom segments to be used in the report (or use the ones provided with the **track_error** method as default ones).

**Countly.log_error (error, segments):**

**Asynchronous**

```javascript
try{
  //do something here
}
catch(ex){
  //report error to Countly
  Countly.q.push(['log_error', ex]);
}
```

**Synchronous**

```javascript
try{
  //do something here
}
catch(ex){
  //report error to Countly
  Countly.log_error(ex);
}
```

For fatal errors you can use recordError function which takes three parameters; first, an error object with a stack key that has the error message value, second, a boolean which is false to indicate the fatality of the error and lastly segments object (optional) for custom crash segments for any extra information that you want to deliver with custom key value pairs. You can use this same function for nonfatal errors too by just setting the boolean value to true.

**Countly.recordError(error, nonFatal, segments):**

**Asynchronous**

```javascript
  const error = {stack: 'Your error message here'};
  //report fatal error to Countly
  Countly.q.push(['recordError', error, nonFatal, segments]);
```

**Synchronous**

```javascript
  const error = {stack: 'Your error message here'};
  //report fatal error to Countly
  Countly.recordError(error, nonFatal, segments);
```

To better understand what your users did prior to receiving an error, you may leave breadcrumbs throughout the code on different user actions. These breadcrumbs will then be combined in a single log and reported to the server as well.

**Asynchronous**

```javascript
Countly.q.push(['add_log', "user clicked button a"]);
```

**Synchronous**

```javascript
Countly.add_log("user clicked button a");
```

### Symbolication

> [!WARNING]
> **Enterprise**
>
> Crash symbolication is available for [Countly Enterprise](https://count.ly/enterprise-edition) users.

If the js files you serve are minified, transpiled or otherwise processed from your source files, you can use symbolication. With symbolication, your stacktraces will correctly point to the lines on the source files, which will help your developers debug crashes and errors. Here's an example:

**JS Symbolication input sample**

```text
ReferenceError: undefined_function is not defined
    at r (file:///home/atak/Work/Countly/sample-app/dist/main.js:2:140)
    at HTMLButtonElement.document.getElementById.onclick (file:///home/atak/Work/Countly/sample-app/dist/main.js:2:521)
```

**JS Symbolication output sample**

```text
ReferenceError: undefined_function is not defined
    at undefined_function (src/index.js:30:4)
    at cause_error (src/index.js:37:10)
```

There are a number of JavaScript build tools and countless way to configure them so laying out the steps for producing a source map file for each one would take quite a while. We will focus on webpack for brevity and simplicity.

When using webpack configuration, the [devtool](https://webpack.js.org/configuration/devtool/) option to generate project source maps, keep in mind that options used to attain more verbose information might take longer to build. You must choose an option that generates the source map as a separate file and not inline with the final js file. After setting this, your builds will produce a source map file ending in `.map`, which is the source map file you will upload to your Countly server.

To start symbolicating your errors you just need to upload your source map file to your Countly instance via the side menu > Improve > Errors > Manage Symbols. In this view, the source map files you have uploaded are listed. To upload one, you click the "Add Debug Symbol File", fill the symbol type and app version fields accordingly and upload your `.map` file. With your source map file uploaded, you can symbolicate the crash reports for that app version on Countly. For more information, see [Crash Symbolication](https://support.count.ly/hc/en-us/articles/360037261472-Crash-symbolication) documentation.
