---
title: "A Deeper Look at SDK Concepts > Using Web SDK Inside a Flutter Web App"
id: 9290669873305
url: https://support.countly.com/hc/en-us/articles/9290669873305-A-Deeper-Look-at-SDK-Concepts
section: "Advanced"
edited_at: 2026-12-01T16:19:35Z
page: ../a-deeper-look-at-sdk-concepts.md
---

## Using Web SDK Inside a Flutter Web App

> [!NOTE]
> The [Countly Flutter SDK](https://support.countly.com/hc/en-us/articles/360037944212) supports Flutter web apps itself, WebAssembly builds included. Use it instead of the steps below, which call the Web SDK directly through `dart:js`. WebAssembly builds do not support `dart:js`.

One of the ways to execute JavaScript in Dart is to use Dart:js library (another way would be to use its superset, the 'js' library). Using this library you can use the Countly methods inside your Dart code. However it depends on you defining the functions you will use before hand. So an example strategy to use Web SDK inside a Flutter Web App would go through these steps:

- Add a new '.js' file in 'web' folder of your project
- Inside that file set some methods to call later:

```javascript
// lets say inside the my_methods.js file you have created
function sendEvent(key) {
    Countly.add_event({key: key});
}
```

- At the 'head' tag of index.html add this file and Countly script as a source:

```html
<script type='text/javascript' src='https://cdn.jsdelivr.net/npm/countly-sdk-web@latest/lib/countly.min.js' defer></script>
<script src="my_methods.js" defer></script>
<body>
<script>
// ... Flutter related code here

// initialize Countly
Countly.init({
   app_key: "YOUR_APP_KEY",
   url: "https://xxx.count.ly"
});
</script>
</body>
```

- Now in flutter import dart:js
- And use js.context.callMethod('method_name',['args']) to call those methods:

```java
import 'dart:js' as js; // import the library

// ... your other code here

// lets say you have a button that triggers this function:
void webEvent() {
   js.context.callMethod('sendEvent',['some_key']); // call the method from my_methods.js
}
```

Now you should be able to send an event with a key you want in your code. You can change things according to your own project inspiring from these basic principles.
