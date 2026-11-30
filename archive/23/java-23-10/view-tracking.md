---
title: "Java (23.10) > View Tracking"
id: 28213661170073
url: https://support.countly.com/hc/en-us/articles/28213661170073-Java-23-10
section: "SDK Archive"
edited_at: 2026-11-03T19:15:41Z
page: ../java-23-10.md
---

## View Tracking

You can track views of your application by the Java SDK. By views, you can also create [flows](https://support.count.ly/hc/en-us/articles/4444616740249) to see view transitions.

### Manual View Reporting

The Countly Java SDK provides manual reporting of views. View reporting functions can track and decide whether or not the view is the first. They end the previous views if they are still ongoing. You can use the below functions to report views:

Calling this function will retrieve a view with the given name. If such a view does not exist, the SDK will create it internally and immedietelly start it,

```
Countly.instance().view(String name);
```

If you want to signify that the recorded view is the first view in the session, you would set the "start" parameter to "true".,

```
Countly.instance().view(String name, boolean start);
```

You can stop views by `stop(boolean lastView)`on the stored or retrieved View object.

You can specifiy if that view was the last one by providing "true" to the boolean parameter.

```java
View view = Countly.instance().view("logout_page");
view.stop(true);
```
