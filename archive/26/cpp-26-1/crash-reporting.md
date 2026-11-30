---
title: "C++ (26.1) > Crash Reporting"
id: 29703740642716
url: https://support.countly.com/hc/en-us/articles/29703740642716-C-26-1
section: "SDK Archive"
edited_at: 2026-08-19T13:41:45Z
page: ../cpp-26-1.md
---

## Crash Reporting

The Countly SDK for C++ can collect [Crash Reports](http://resources.count.ly/docs/introduction-to-crash-reporting-and-analytics), which you may examine and resolve later on the server.

In the SDK all crash-related functionalities can be browsed from the returned interface on:

```cpp
countly.crash()
```

### Handled Exceptions

You might catch an exception or similar error during your app’s runtime. You may also log these handled exceptions to monitor how and when they are happening. To log handled exceptions use the following code snippet:

```cpp
/*any additional info can be provided as a segmentation*/
std::map<std::string, std::string> segmentation = {
  {"platform", "ubuntu"},
  {"time", "60"},
};

/*should create the crashMetrics map*/
std::map<std::string, std::string> crashMetrics;

/*mandatory values*/
crashMetrics["_os"] = "Android"; # your OS info
crashMetrics["_app_version"] = "1.22";

/*any optional info*/
crashMetrics["_cpu"] = "armv7"; 

countly.crash().recordException("title", "stackTrace", true, crashMetrics, segmentation);
```

`recordException` expects the parameters below:

- `title` - a string that describes the exception.
- `stackTrace` - a string that describes the contents of the call stack.
- `fatal` - set true if the error is fatal.
- `crashMetrics` - key/values contain device information e.g., app version, OS.
- `segments` - custom key/values to be reported.

`crashMetrics` is a map that contains the core information about the crash you want to capture and report. If it is not properly formed, your Countly server would not be able to recognize and interpret your crash report and you would not be able to observe the error from your server. There are two mandatory key-value pairs that you need to fill when forming the `crashMetrics` object. These are _os and_app_version keys. Any other keys are optional, so you can add more key-value pairs to form a detailed crash report from the available options shown below:

```cpp
std::map<std::string, std::string> crashMetrics;

/*mandatory values*/
crashMetrics["_os"] = "Android"; /*your OS info*/
crashMetrics["_app_version"] = "22.06.1"; /*SDK version*/

/*optional values*/
crashMetrics["_os_version"] = "4.1";
crashMetrics["_manufacture"] = "Samsung"; /*may not be provided for ios or be constant, like Apple*/
crashMetrics["_device"] = "Galaxy S4"; /*model for Android, iPhone1,1 etc for iOS*/
crashMetrics["_resolution"] = "1900x1080"; /*SDK version*/
crashMetrics["_cpu"] = "armv7"; /*type of cpu used on device (for ios will be based on device)*/
crashMetrics["_opengl"] = "2.1"; /*version of open gl supported*/
crashMetrics["_ram_current"] = "1024"; /*in megabytes*/
crashMetrics["_ram_total"] = "4096"; /*in megabytes*/
crashMetrics["_disk_current"] = "3000"; /*in megabytes*/
crashMetrics["_disk_total"] = "10240"; /*in megabytes*/
crashMetrics["_bat"] = "99"; /*battery level from 0 to 100*/
crashMetrics["_orientation"] = "portrait"; /*in which device was held, landscape, portrait, etc*/
crashMetrics["_root"] = "false"; /*true if device is rooted/jailbroken, false or not provided if not*/
crashMetrics["_online"] = "false"; /*true if device is connected to the internet (WiFi or 3G), false or not provided if not connected*/
crashMetrics["_muted"] = "false"; /*true if volume is off, device is in muted state*/
crashMetrics["_background"] = "false"; /*true if app was in background when it crashed*/
crashMetrics["_run"] = "2000"; /*running time since app start in seconds*/
```

### Crash Breadcrumbs

Throughout your app, you can leave crash breadcrumbs. They are short string logs that would ideally describe the previous steps that were taken in your app before the crash. After a crash happens, they will be sent together with the crash report.

The following command adds a crash breadcrumb:

```cpp
countly.crash().addBreadcrumb("breadcrumb");
```

The SDK stores a maximum of **100** breadcrumbs by default. When this limit is reached, the oldest breadcrumb is removed before adding a new one.
