---
title: "Web analytics (JavaScript) (25.4.X) > User Profiles"
id: 25401720887068
url: https://support.countly.com/hc/en-us/articles/25401720887068-Web-analytics-JavaScript-25-4-X
section: "Legacy SDK Docs"
edited_at: 2026-11-03T19:15:28Z
page: ../web-analytics-javascript-25-4-x.md
---

## User Profiles

### User Details

You can provide Countly with user information like a username or email address. This will allow you to distinguish user on the "User Profiles" tab, which is available with [Countly Enterprise Edition](http://count.ly/enterprise-edition).

> [!WARNING]
> If a parameter is set as an empty string, it will be deleted on the server side.

The list of possible parameters you may pass:

**Asynchronous**

```javascript
Countly.q.push(['user_details',{
  "name": "Arturs Sosins",
  "username": "ar2rsawseen",
  "email": "test@test.com",
  "organization": "Countly",
  "phone": "+37112345678",
  //Web URL to picture
  "picture": "https://pbs.twimg.com/profile_images/1442562237/012_n_400x400.jpg", 
  "gender": "M",
  "byear": 1987, //birth year
  "custom":{
    "key1":"value1",
    "key2":"value2",
    ...
  }
}]);
```

**Synchronous**

```javascript
Countly.user_details({
  "name": "Arturs Sosins",
  "username": "ar2rsawseen",
  "email": "test@test.com",
  "organization": "Countly",
  "phone": "+37112345678",
  //Web URL pointing to user picture
  "picture": "https://pbs.twimg.com/profile_images/1442562237/012_n_400x400.jpg", 
  "gender": "M",
  "byear": 1987, //birth year
  "custom":{
    "key1":"value1",
    "key2":"value2",
    ...
  }
 });
```

For uploading a user profile picture file directly:

**Asynchronous**

```javascript
// assuming you have an input element that accepts images
var fileInput = document.getElementById("profilePicInput");
var file = fileInput.files[0];
if (!file) {
    alert("Please select an image file.");
    return;
}
Countly.q.push(["uploadUserProfilePicture", file]);
```

**Synchronous**

```javascript
// assuming you have an input element that accepts images
var fileInput = document.getElementById("profilePicInput");
var file = fileInput.files[0];
if (!file) {
    alert("Please select an image file.");
    return;
}
Countly.uploadUserProfilePicture(file);
```

### Modifying Custom Data

Additionally, you may perform different manipulations on custom data values, such as incrementing the current value on the server or storing an array of values under the same property.

After using modifiers, don't forget to call `userData.save` to send data to server.

The list of available methods may be found below:

**Asynchronous**

```javascript
Countly.q.push(['userData.set', key, value]) //set custom property
Countly.q.push(['userData.unset', key]) //remove custom property
Countly.q.push(['userData.set_once', key, value]) //set custom property only if property does not exist
Countly.q.push(['userData.increment', key]) //increment value in key by one
Countly.q.push(['userData.increment_by', key, value]) //increment value in key by provided value
Countly.q.push(['userData.multiply', key, value]) //multiply value in key by provided value
Countly.q.push(['userData.max', key, value]) //save max value between current and provided
Countly.q.push(['userData.min', key, value]) //save min value between current and provided
Countly.q.push(['userData.push', key, value]) //add value to key as array element
Countly.q.push(['userData.push_unique', key, value]) //add value to key as array element, but only store unique values in array
Countly.q.push(['userData.pull', key, value]) //remove value from array under property with key as name
Countly.q.push(['userData.save']) //send userData to server
```

**Synchronous**

```javascript
Countly.userData.set(key, value) //set custom property
Countly.userData.set_once(key, value) //set custom property only if property does not exist
Countly.userData.increment(key) //increment value in key by one
Countly.userData.increment_by(key, value) //increment value in key by provided value
Countly.userData.multiply(key, value) //multiply value in key by provided value
Countly.userData.max(key, value) //save max value between current and provided
Countly.userData.min(key, value) //save min value between current and provided
Countly.userData.push(key, value) //add value to key as array element
Countly.userData.push_unique(key, value) //add value to key as array element, but only store unique values in array
Countly.userData.pull(key, value) //remove value from array under property with key as name
Countly.userData.save() //send userData to server
```

### Orientation Tracking

Orientation tracking is enabled by default and will be sent if the required "user" consent is given (if enabled). Countly will report the device orientation once a session starts, and at any time the orientation changes.

You may disable orientation tracking by providing the enable_orientation_tracking setting when initializing the SDK as follows.

**Asynchronous**

```javascript
// in your Countly init script
Countly.enable_orientation_tracking = false;
```

**Synchronous**

```javascript
//to disable orientation tracking
Countly.init({
  app_key:"YOUR_APP_KEY",
  url: "https://try.count.ly",
  enable_orientation_tracking: false //this will disable orientation tracking
});
```
