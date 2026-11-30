---
title: "Web analytics (JavaScript) (20.11) > Helper methods"
id: 4408793793689
url: https://support.countly.com/hc/en-us/articles/4408793793689-Web-analytics-JavaScript-20-11
section: "SDK Archive"
edited_at: 2026-10-01T21:08:16Z
page: ../web-analytics-javascript-20-11.md
---

## Helper methods

Helper methods were created to allow you to easily track the most common actions on your web.

> [!WARNING]
> **Choose your helper methods carefully.**
>
> The helper methods we provide below are both for synchronous and asynchronous tracking code. Choose the right helper method depending on your implementation.

### Track Sessions

This method will automatically track user sessions by calling begin, extend, and end session methods.

**Asynchronous**

```javascript
Countly.q.push(['track_sessions']);
```

**Synchronous**

```javascript
Countly.track_sessions();
```

### Track Pageviews

This method will track the current pageview by using location.path as the page name and then reporting it to the server.

**Asynchronous**

```javascript
Countly.q.push(['track_pageview']);
```

**Synchronous**

```javascript
Countly.track_pageview();
```

For Ajax updated contents and single page web applications, pass the page name as a parameter to record the new page view.

**Asynchronous**

```javascript
Countly.q.push(['track_pageview','pagename']);
```

**Synchronous**

```javascript
Countly.track_pageview("pagename");
```

Here is a good example if your single-page app uses URL hash.

**Asynchronous**

```javascript
Countly.q.push(['track_pageview',location.pathname+location.hash]);

$(window).on('hashchange', function() {
  Countly.q.push(['track_pageview',location.pathname+location.hash]);
});
```

**Synchronous**

```javascript
Countly.track_pageview(location.pathname+location.hash);

$(window).on('hashchange', function() {
  Countly.track_pageview(location.pathname+location.hash);
});
```

In some cases, you might like to ignore some URLs to exclude from tracking, such as dynamic URLs that include the user ID in the URL, internal URLs, or for any other reason. You may do so by providing another parameter with a list of strings of views to ignore or a list of regular expressions to ignore.

**Asynchronous**

```javascript
//Ignoring specific page
Countly.q.push(['track_pageview',["/test-page"]]);

//Ignoring multiple specific pages
Countly.q.push(['track_pageview',["/test1", "/test2", "/test3"]]);

//Ignoring all /download/{download_id} pages but not /download page
Countly.q.push(['track_pageview',["/download/*"]]);

//Ignoring specific page while providing custom values (like hash value) for page view
Countly.q.push(['track_pageview', location.pathname+location.hash,["/test-page"]]);
```

**Synchronous**

```javascript
//Ignoring specific page
Countly.track_pageview(["/test-page"]);

//Ignoring multiple specific pages
Countly.track_pageview(["/test1", "/test2", "/test3"]);

//Ignoring all /download/{download_id} pages but not /download page
Countly.track_pageview(["/download/*"]);

//Ignoring specific page while providing custom values (like hash value) for page view
Countly.track_pageview(location.pathname+location.hash, ["/test-page"]);
```

Optionally, you may provide view segments (key/value pairs) to track them with the view (as the third parameter). There is a list of reserved segment keys that should not be used:

- start
- visit
- bounce
- end
- name
- domain
- view
- segment
- platform

**Asynchronous**

```javascript
//Provide view segments
Countly.q.push(['track_pageview', null, null, {theme:"red", mode:"fullscreen"}]);
```

**Synchronous**

```javascript
//Provide view segments
Countly.track_pageview(null, null, {theme:"red", mode:"fullscreen"});
```

### Overriding view name and URL getters

There are cases when determining the view name requires more complex logic, and in some cases, you will need to separate the URL and the View naming. This is done so you may still have some business logic view names, yet you have the valid URL underneath them to view action maps, such as clicks and scrolls.

To do so you may define the view name and URL getter functions. That way you won’t need to provide separate view names, rather the SDK will use this getter function to receive the proper view name and the URL you would like to use.

Here is an example of how to create a getter for View and URL.

**View getter**

```javascript
Countly.getViewName = function(){
  //get base for our view
  var view = location.pathname;
  
  //if this is a page with dynamic id, we don't need id itself
  if (view.startsWith("/id/")) {
      view = "/id";
  }
  
  //now let's beautify the name
  //remove first character which always is slash (/)
  view = view.substring(1);
  
  //split by sub paths and use spaces instead
  view = view.split("/").join(" ");
  
  //upper case first letter
  view[0].toUpperCase() + view.substring(1)
  
  //return beautified view name
  return view;
}
```

**URL getter**

```javascript
Countly.getViewUrl = function(){
  //we want to have path and query string and hash as url
  return location.pathname + location.search + location.hash;
};
```

### Track Clicks / Heatmaps (Countly Enterprise)

This method will automatically track clicks on the last reported view and display them on the heatmap.

**Asynchronous**

```javascript
Countly.q.push(['track_clicks']);
```

**Synchronous**

```javascript
Countly.track_clicks();
```

In the event you are facing issues with viewing heatmaps, kindly go through this [Troubleshooting guide](https://resources.count.ly/docs/view-analytics#section-troubleshooting).

> [!NOTE]
> **Important notification about viewing heatmaps with HTTP/HTTPS content:**
>
> Note that browsers do not allow loading HTTP iframe content on HTTPS websites. For this reason, if you are using HTTPS on your Countly instance, you will only be able to view HTTPS content and no HTTP page content will be visible.

After you integrate the JS SDK and start sending click data, all generated heatmaps may be viewed under Analytics > Page views, as shown below:

![](https://count.ly/images/guide/b893929-11.png)

### Track Scrolls / Scroll heatmaps (Countly Enterprise)

This method will automatically track scrolls on the last reported view and display them on the heatmap.

**Asynchronous**

```javascript
Countly.q.push(['track_scrolls']);
```

**Synchronous**

```javascript
Countly.track_scrolls();
```

As with Click Heatmaps, collected data is viewable under Analytics > Page views. You may change the heatmap type on the top bar once a view is open.

![](https://count.ly/images/guide/5bc44bc-topbar.png)

### Track link clicks

This method will track clicks to specific links and will report events with the **linkClick** key as well as the link's text, ID, and URLs as segments.

All links will automatically be tracked by default for the entire page, but you may provide the parent node as a parameter for which to track link clicks.

**Asynchronous**

```javascript
Countly.q.push(['track_links']);
```

**Synchronous**

```javascript
Countly.track_links();
```

As soon as you include this one-liner coder, you will automatically be able to see the "linkClick" event in your dashboard as data flows in with the text, ID, and URLs as segments.

### Track form submissions

This method will automatically track form submissions and collect form data. It will then input values in the form and report them as a Event with the **formSubmit** key.

All forms will automatically be tracked by default for the entire page, but you may provide the parent node as a parameter for which to track forms.

The second parameter controls whether to collect hidden inputs or not. Hidden inputs are not collected by default.

**Asynchronous**

```javascript
//will not collect hidden inputs
Countly.q.push(['track_forms']);

//will collect hidden inputs
Countly.q.push(['track_forms', null, true]);
```

**Synchronous**

```javascript
//will not collect hidden inputs
Countly.track_forms();

//will collect hidden inputs
Countly.track_forms(null, true);
```

### Report conversion

When using Countly attribution analytics, you may also report conversions to the Countly server, e.g. when a visitor purchases an item or registers on your site.

If a user visits your website through the Countly campaign link, the campaign information will be automatically stored by default for this user and used when reporting conversion. If conversion has not yet been reported, the campaign information will be overwritten when that user visits through another campaign link. When you report the conversion, it would report the latest campaign user used to access your website.

However, you may also overwrite that data and provide any specific campaign ID for which you would like to report conversion.

Conversion will not be reported if there is no stored campaign data and you have yet to provide a campaign ID.

Note: Conversion for each user may only be reported once, all other conversions will be ignored for that same user.

**Asynchronous**

```javascript
//user stored conversion data
Countly.q.push(['report_conversion']);

//or provide campaign id yourself
Countly.q.push(['report_conversion', "MyCampaignID"]);
```

**Synchronous**

```javascript
//user stored conversion data
Countly.report_conversion();

//or provide campaign id yourself
Countly.report_conversion("MyCampaignID");
```

### Report feedback

In case you don't want to use Countly provided feedback and rating UI, you may use your own UI and simply report collected data to Countly.

**Asynchronous**

```javascript
//user feedback
Countly.q.push(['report_feedback', {
    widget_id:"1234567890",
    contactMe: true,
    rating: 5,
    email: "user@domain.com",
    comment: "Very good"
}]);
```

**Synchronous**

```javascript
//user feedback
Countly.report_feedback({
    widget_id:"1234567890",
    contactMe: true,
    rating: 5,
    email: "user@domain.com",
    comment: "Very good"
});
```

### Report NPS and Surveys

There are two types of surveys available - NPS and Basic survey.

Both NPS and Survey use the same API to fetch feedbacks from the server as well as to display them to the end user.

**Asynchronous**

```javascript
//Fetch user's NPS and Survey feedbacks from the server
Countly.q.push(['get_available_feedback_widgets', feedbackWidgetsCallback]);

//Surveys feedback callback function
function feedbackWidgetsCallback(countlyPresentableFeedback, err) {
    if (err) {
        console.log(err);
        return;
    }
  
    //The available feedback types are nps and survey, decide which one to show
    var countlyFeedbackWidget = countlyPresentableFeedback[0];
    
    //Display the feedback widget to the end user 
    Countly.present_feedback_widget(countlyFeedbackWidget);
}
```

**Synchronous**

```javascript
//Fetch user's NPS and Survey feedbacks from the server
Countly.get_available_feedback_widgets(feedbackWidgetsCallback);

//Surveys feedback callback function
function feedbackWidgetsCallback(countlyPresentableFeedback, err) {
    if (err) {
      console.log(err);
        return;
    }
    
    //The available feedback types are nps and survey, decide which one to show
    var countlyFeedbackWidget = countlyPresentableFeedback[0];
    
    //Display the feedback widget to the end user    
    Countly.present_feedback_widget(countlyFeedbackWidget);
}
```

Note: Feedback widget's show policies are handled internally by the web sdk.

### Report device orientation

By default, Countly reports the device orientation once a session starts, and at any time the orientation changes. In case you need to force reporting orientation, you may call the following method.

**Asynchronous**

```javascript
//user stored conversion data
Countly.q.push(['report_orientation', "portrait"]);
```

**Synchronous**

```javascript
//user stored conversion data
Countly.report_orientatio("portrait");
```

### Opt in / Opt out

The Countly SDK will always be opt in by default, but you may easily disable all tracking by selecting the **opt_out** method. It will also persistently save settings and prevent tracking after page reloads. Select **opt_in** to resume tracking.

**Asynchronous**

```javascript
//to stop tracking user data call
Countly.q.push(['opt_out']);

//to resume tracking user data call
Countly.q.push(['opt_in']);
```

**Synchronous**

```javascript
//to stop tracking user data call
Countly.opt_out();

//to resume tracking user data call
Countly.opt_in();
```

Disabling tracking for specific users is more than sufficient for most cases. However, should you desire more granular feature controls, checkout the [GDPR section](https://support.count.ly/hc/en-us/articles/360037441932-Web-analytics-JavaScript-#section-gdpr-consent-management).

> [!NOTE]
> **Opt out by default**
>
> If you would like to have opt out selected by default, combine these methods with the initial setting **ignore_visitor** on the Countly init object.
