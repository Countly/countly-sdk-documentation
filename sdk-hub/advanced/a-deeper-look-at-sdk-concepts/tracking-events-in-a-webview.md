---
title: "A Deeper Look at SDK Concepts > Tracking Events in a WebView"
id: 9290669873305
url: https://support.countly.com/hc/en-us/articles/9290669873305-A-Deeper-Look-at-SDK-Concepts
section: "Advanced"
edited_at: 2026-11-30T13:15:48Z
page: ../a-deeper-look-at-sdk-concepts.md
---

## Tracking Events in a WebView

Incase you are using a WebView in your application, you can establish communication between the WebView and the native application. This will allow you to send data from the WebView to the native application and vice versa.

This can be used to track information that happens inside the WebView and send it to the native application. For example, if you have a WebView that is used to display a web page, you can track the page views inside the WebView and send them to the native application. The native application can then send this information to Countly.

### Tracking from Host or Child

There are two scenarios which can shape the nature of this communication:

The first is when you want to track everything from the SDK running in the native application. In this case, the WebView would be sending information(events) to the native application and the native application would be using this information to send events.

The second scenario is when you want to track events happening inside the WebView from an SDK running inside the web app on that view. In this case, the native application would send the current device ID to the WebView and the WebView would use this device ID to send events directly to the server. In this scenario if session tracking is desired it should only be done in the native application.

Here we will demonstrate two methods to establish communication between the WebView and the native application. Each for different platforms and scenarios mentioned above.

### Tracking Depending on the Native Platform

#### Android

##### Tracking Events from the WebView

To track events happening inside the web app, that the user is interacting with through the WebView, with the SDK running on that web app (it is assumed to be Web SDK here) you would need to send device ID of the user to that SDK from the native app and you would need to modify the init configuration of the SDK running on that web app.

Assuming you have already created a WebView in your native application, next you would need to enable the JavaScript and local storage access on that WebView:

```java
// for example
private WebView webView;
webView = findViewById(R.id.webview);
WebSettings webSettings = webView.getSettings();
webSettings.setJavaScriptEnabled(true); // Enable JS
webSettings.setDomStorageEnabled(true); // Enable local storage access
webView.setWebViewClient(new WebViewClient());
```

Then you would need to load the URL of the web app by adding device ID to the search query:

```java
String deviceID = Countly.sharedInstance().deviceId().getID(); // get device ID
webView.loadUrl("https://your.web.app.address?cly_device_id=" + deviceID);
```

This way when the SDK is initialized inside the WebView it would use the device ID you provided. During the initialization of the SDK of your web app you would need to set 'clear_stored_id' to true or set the 'storage' to 'none':

```javascript
Countly.init({
   app_key: "YOUR_APP_KEY",
   url: "https://xxx.count.ly",
   clear_stored_id: true,
   // OR you can use:
   // storage: "none"
});
```

From this point on all events you send with the web SDK on that web app would be registered for the same user that was using the native app. A key point here is to not track sessions with the Web SDK if you are already tracking it at the native app.

##### Tracking Events from the Native App

There are three things that need to be done to establish communication between the WebView and the native application on Android:

- To enable JavaScript in the WebView
- Add a JavaScript Interface that expects a message (and sends an event with it)
- Use the method that sends a message to native side at the web app

Here is an example of how to send events from WebView to the native application assuming you have set a WebView:

```java
// for example you have set up a WebView like this
private WebView webView;
webView = findViewById(R.id.webview);
WebSettings webSettings = webView.getSettings();
webSettings.setJavaScriptEnabled(true); // Enable JS here
webSettings.setDomStorageEnabled(true);
webView.addJavascriptInterface(new JSBridge(), "JSBridge"); // Add JS Interface
webView.setWebViewClient(new WebViewClient());
```

We will need a class where we define the method we will use to send a message from web app:

```java
// Define the class we will add with JS Interface
class JSBridge {
    @JavascriptInterface
    public void communicate(String key) { // method that will get message 
        Countly.sharedInstance().events().recordEvent(key); // record an event with message
    }
}
```

Then on the WebView side, you can send messages to the native application using the method we created in our class at native side. Here is an example of how to do this:

```javascript
// create a function that uses the JSBridge we have declared at native side
function sendMessage(message) {
  JSBridge.communicate(message);
}
```

Calling this method with a message you provide would result in that message to be used as a key of an event and recorded at the native side by the SDK running there.

#### iOS

##### Tracking Events from the WebView

To track events inside the WebView the only thing you need to do at the native side is to pass the device ID of the user:

```objectivec
// Lets assume you have a WebView like this
import UIKit
import WebKit
class ViewController: UIViewController, WKUIDelegate, WKScriptMessageHandler {
  var webView: WKWebView!

  override func loadView() {
    let webConfiguration = WKWebViewConfiguration()
    webView = WKWebView(frame: .zero, configuration: webConfiguration)
    webView.configuration.preferences.javaScriptEnabled = true
    webView.uiDelegate = self
    view = webView
  }
  override func viewDidLoad() {
    super.viewDidLoad()
    
    // get device ID
    let id = Countly.sharedInstance().deviceID()
    
    // your web app url + device ID
    let myURL = URL(string:"https://your.app.url?cly_devide_id=" + id)
    let myRequest = URLRequest(url: myURL!)
    webView.load(myRequest)
  }
}
```

At your web app initialize the SDK like this:

```javascript
// Making sure that SDK does not try to use the device ID from storage
Countly.init({
   app_key: "YOUR_APP_KEY",
   url: "https://xxx.count.ly",
   clear_stored_id: true,
   // OR you can use:
   // storage: "none"
});
```

Now you can use the SDK inside the web app as normal and all events would be registered under the user from the native app. Session tracking should not be enabled inside the web app if it was enabled at the native side.

##### Tracking Events from the Native App

To track events from your native app you can use a simple userContentController and pass a message from the WebView which then you can use for sending events or more:

```objectivec
// Lets assume you have a WebView like this
import UIKit
import WebKit
class ViewController: UIViewController, WKUIDelegate, WKScriptMessageHandler {
  
  // Controller logic here
  func userContentController(_ userContentController: WKUserContentController, didReceive message: WKScriptMessage) {
    // You can create an event with message from JS side here
    print(message.body)
    Countly.sharedInstance().recordEvent(message.body)
  }

  var webView: WKWebView!
  var webHandler: String = "jsHandler" // handler name. We will use this at WebView

  override func loadView() {
    let webConfiguration = WKWebViewConfiguration()
    webView = WKWebView(frame: .zero, configuration: webConfiguration)
    webView.configuration.preferences.javaScriptEnabled = true
    
    // Assign controller here
    let contentController = WKUserContentController()
    webView.configuration.userContentController = contentController
    webView.configuration.userContentController.add(self, name: webHandler)
  
    webView.uiDelegate = self
    view = webView
  }
  override func viewDidLoad() {
    super.viewDidLoad()
    let myURL = URL(string:"https://your.app.url") // your web app url
    let myRequest = URLRequest(url: myURL!)
    webView.load(myRequest)
  }
}
```

At your web app create a function like this:

```javascript
// You can call this function inside your web app to send a message to your native app
function sendMessage(param) {
  try {
    window.webkit.messageHandlers.jsHandler.postMessage(param); // we send message here
  } catch (error) {
    // log or sth else
  }
}
```
