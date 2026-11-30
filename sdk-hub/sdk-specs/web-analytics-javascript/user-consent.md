---
title: "Web analytics (JavaScript) > User Consent"
id: 360037441932
url: https://support.countly.com/hc/en-us/articles/360037441932-Web-analytics-JavaScript
section: "SDK Specs"
edited_at: 2026-11-30T13:08:56Z
page: ../web-analytics-javascript.md
---

## User Consent

This section talks about how to set up GDPR compliant consent management with the Countly Web SDK.

If consent management is enabled then features of the SDK would require consent to be provided before start working. This way you would have full control over your user tracking in every part of your website.

It should be noted that there is no persistency for consent state in the SDK and the developer is fully responsible for saving/keeping the state of the user's consent before providing it to the SDK.

### Feature Names

The SDK provides different features for consent. You may check all the supported features for the current SDK by checking the **Countly.features** property. Here is a list containing all the properties with explanations:

- sessions - tracks when, how often, and how long users use your website
- events - allows your events to be sent to the server
- views - allows for the views/pages accessed by a user to be tracked
- scrolls - allows a user’s scrolls to be tracked on the heatmap
- clicks - allows a user’s clicks and link clicks to be tracked on the heatmap
- forms - allows a user’s form submissions to be tracked
- crashes - allows JavaScript errors to be tracked
- attribution - allows direct attribution tracking
- users - allows user information, including custom properties, to be collected/provided
- star-rating - allows user rating and feedback tracking through rating widgets
- feedback - allows survey, nps and rating widgets usage and reporting
- apm - allows performance tracking of application by recording traces
- location - allows a user’s location (country, city area) to be recorded
- remote-config - allows users to download remote config from the server
- content - allows content (content zone and journey content) to be fetched and shown
- push - allows the visitor to be subscribed to push notifications and their notification clicks to be recorded

### Setup During Init

To enable consent management mode ( and to disable tracking until consent is given for a specific feature), all you need to do is pass true to the **require_consent** config flag during SDK initialization.

**Asynchronous**

```javascript
// in your Countly init script
Countly.require_consent = true;
```

**Synchronous**

```javascript
Countly.init({
  app_key: "YOUR_APP_KEY",
  url: "https://your.server.ly",
  require_consent: true // this will enable consent management
});
```

### Changing Consent

Upon a visitor’s arrival to your website, you could check if you already have consent from this visitor. If not, you could present them with a popup explaining what will be tracked and allow them to consent to tracking. When a user selects the consent preferences, you should persistently store it, and on each Countly load, let Countly know for which features the user gave consent by calling the **Countly.add_consent** method and passing one or multiple features (as an array).

Also you can also allow the user to change their mind regarding separate settings and when changes are going to be made you can call the **Countly.add_consent** or **Countly.remove_consent** methods to allow Countly to track specific features or disable tracking for them.

Here is a high-level example of how it could look:

**Asynchronous**

```javascript
// to add consent {string|array}
Countly.q.push(['add_consent', feature]);

// to remove consent {string|array}
Countly.q.push(['remove_consent', feature]);
```

**Synchronous**

```javascript
// to add consent {string|array}
Countly.add_consent(feature)

// to remove consent {string|array}
Countly.remove_consent(feature)
```

### Feature Groups

Depending on your website and use case, you may also want to combine some of the features into one using the **group_features** method.

**Grouping features**

```javascript
Countly.group_features({
  activity:["sessions","events","views"],
  interaction:["scrolls","clicks","forms"]
});
//After this call Countly.add_consent("activity") to allow "sessions","events","views"
//or call Countly.add_consent("interaction") to allow "scrolls","clicks","forms"
//or call Countly.add_consent("crashes") to allow some separate feature
```

**One group for everything**

```javascript
Countly.group_features({
  all:["apm","attribution","clicks","content","crashes","events","feedback","forms","location","push","remote-config","scrolls","sessions","star-rating","users","views"]
});
//After this call Countly.add_consent("all") to allow all features
```

Feature lists and groups written for an SDK version before 26.8.0 do not include the `content` and `push` features. Add them if you use the content zone or web push.
