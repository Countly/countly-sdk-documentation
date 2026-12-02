---
title: "Web analytics (JavaScript) (25.4.X) > Other Features and Notes > GA Adapter"
id: 25401720887068
url: https://support.countly.com/hc/en-us/articles/25401720887068-Web-analytics-JavaScript-25-4-X
section: "Legacy SDK Docs"
edited_at: 2026-12-01T10:14:29Z
page: ../../web-analytics-javascript-25-4-x.md
---

### GA Adapter

If you are using Google Universal Analytics in your website and you would also like to integrate Countly to your project, GA Adapter plugin can help you send your Google Analytics data also to your Countly server without any extra integration. This plugin will recognize your Google Analytics data and convert them into Countly events and send it to your server, so you can observe your analytics data from your Countly dashboard with ease.

There are 3 steps you have to follow to enable the GA Adapter plugin:

1. First integrate Countly into your project (You can reach details from [here](https://support.count.ly/hc/en-us/articles/360037441932-Web-analytics-JavaScript-#minimal-setup))
2. Then declare the plugin script before your Google Analytics implementation block
3. Finally, add 'CountlyGAAdapter();' into your Google Analytics snippet

A simple implementation would look something like this:

```javascript
// ...
// ...    
// ... Countly implementation was here
// </script>

// write the correct path to the GA plugin depending on your project structure
<script src="../plugin/ga_adapter/ga_adapter.js"></script>

// Google Analytics implementation
<script>
(function(i,s,o,g,r,a,m){i['GoogleAnalyticsObject']=r;i[r]=i[r]||function(){
(i[r].q=i[r].q||[]).push(arguments)},i[r].l=1*new Date();a=s.createElement(o),
m=s.getElementsByTagName(o)[0];a.async=1;a.src=g;m.parentNode.insertBefore(a,m)
})(window,document,'script','https://www.google-analytics.com/analytics.js','ga');

// add this line into your google analytics snippet to use the GA plugin
CountlyGAAdapter();

// now Countly will recognize the GA commands like below and send them to your Countly server too
ga('create', 'UA-56295140-3', 'auto');
ga('send','event','category','action','label');
ga('send','pageview','page.html');
</script>
```

> [!NOTE]
> You can reach to an example implementation of this plugin from the following link:
>
> [GA Adapter Example](https://github.com/Countly/countly-sdk-web/blob/master/examples/example_ga_adapter.html)
