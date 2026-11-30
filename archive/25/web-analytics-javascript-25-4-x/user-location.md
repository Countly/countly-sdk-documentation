---
title: "Web analytics (JavaScript) (25.4.X) > User Location"
id: 25401720887068
url: https://support.countly.com/hc/en-us/articles/25401720887068-Web-analytics-JavaScript-25-4-X
section: "Legacy SDK Docs"
edited_at: 2026-11-03T19:15:28Z
page: ../web-analytics-javascript-25-4-x.md
---

## User Location

With the SDK integrated into your website, you might want to track your user location. By default, the Countly Server uses the GeoIP database to deduce a user's location from the coming requests (you can check details of it from [here](https://support.count.ly/hc/en-us/articles/4403281285913-User-Visitor-Profiles#h_01HBPA9VW7HRTFJSMHZBA0X9X4)). However the SDK provides the ability to set custom locations for your users.

### Setting Location

There are 3 location parameters that can be provided with the SDK:

- Country code in the two-letter, ISO standard ("jp", "gr" etc.)
- City name ("Kyoto", "Athens" etc.)
- Your user’s IP address

You can provide any of these information while initializing the SDK:

**Asynchronous**

```javascript
// you can directly provide the city and the country code
Countly.city = "Tokyo";
Countly.country_code = "jp";
// or you can provide the ip address
Countly.ip_address = "198.168.1.1";
     
// Initialize the SDK
```

**Synchronous**

```javascript
Countly.init({
  app_key: "YOUR_APP_KEY",
  url: "https://your.server.ly",
  //  you can directly provide the city and the country code
  city: "Tokyo",
  country_code: "jp",
  // or you can provide the ip address    
  ip_address: "198.168.1.1",
});
```
