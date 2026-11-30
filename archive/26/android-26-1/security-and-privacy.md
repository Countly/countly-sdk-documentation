---
title: "Android (26.1) > Security and Privacy"
id: 31949019678108
url: https://support.countly.com/hc/en-us/articles/31949019678108-Android-26-1
section: "SDK Archive"
edited_at: 2026-11-19T10:08:37Z
page: ../android-26-1.md
---

## Security and Privacy

### Parameter Tamper Protection

You may set the optional `salt` to be used for calculating the checksum of requested data which will be sent with each request, using the `&checksum` field. You will need to set exactly the same `salt` on the Countly server. If the `salt` on the Countly server is set, all requests would be checked for the validity of the `&checksum` field before being processed.

```java
CountlyConfig config = new CountlyConfig(this, COUNTLY_APP_KEY, COUNTLY_SERVER_URL);
config.setParameterTamperingProtectionSalt("salt");
Countly.sharedInstance().init(config);
```

### SSL Certificate Pinning

Public key and certificate pinning are techniques that improve communication security by eliminating the threat of [man-in-the-middle attack (MiM)](https://en.wikipedia.org/wiki/Man-in-the-middle_attack) in SSL connections.

When you supply a list of acceptable SSL certificates to Countly SDK with either `countlyConfig.enablePublicKeyPinning()` or `countlyConfig.enableCertificatePinning()`, it will ensure that connection is made with one of the public keys specified or one of the certificates specified respectively. Using whole certificate pinning is somewhat safer, but using public key pinning is preferred since certificates can be rotated and do expire while public keys don't (assuming you don't change your CA).

Pinning is done during init through the CountlyConfig object.

For more information on how to acquire the public key or the certificate, have a look [here](https://support.countly.com/hc/en-us/articles/9290669873305#h_01HDNHXZ2Y30VG0D1TKCYPHJXT).

Here is an example of public key pinning for a example server.

```java
//sample certificate for the countly try server
String[] certificates = new String[] {
  "MIIGnjCCBYagAwIBAgIRAN73cVA7Y1nD+S8rToAqBpQwDQYJKoZIhvcNAQELBQAwgY8xCzAJ"
    + "BgNVBAYTAkdCMRswGQYDVQQIExJHcmVhdGVyIE1hbmNoZXN0ZXIxEDAOBgNVBAcTB1"
    + "NhbGZvcmQxGDAWBgNVBAoTD1NlY3RpZ28gTGltaXRlZDE3MDUGA1UEAxMuU2VjdGln"
    + "byBSU0EgRG9tYWluIFZhbGlkYXRpb24gU2VjdXJlIFNlcnZlciBDQTAeFw0yMDA2MD"
    + "EwMDAwMDBaFw0yMjA5MDMwMDAwMDBaMBUxEzARBgNVBAMMCiouY291bnQubHkwggEi"
    + "MA0GCSqGSIb3DQEBAQUAA4IBDwAwggEKAoIBAQCl9zmATVRwrGRtRQJcmBmA+zc/ZL"
    + "io3YfkwXO2w8u9lnw60J4JpPNn9OnGcxdM+sqbXKU3jTdjY4j3yaA6NlWibq2jU2x6"
    + "HT2sS+I5gFFE/6tO53WqjoMk48i3FkyoJDittwtQrVaRGcP8RjJH0pfXaP+JLrLAgg"
    + "HuW3tCFqYzkWi3uLGVjQbSIRNiXsM3FI0UMEa/x1I3U4hLjMjH28KagZbZLWnHOvks"
    + "AvGLg3xQkS+GSQ+6ARZ2/bGh5O9q4hCCCk0/PpwAXmrOnWtwrNuwHcCDOvuB22JxLd"
    + "t8jQDYrjwtJIvq4Yut8FQPv/75SKoETWWHyxe0x5NsB34UwA/BAgMBAAGjggNsMIID"
    + "aDAfBgNVHSMEGDAWgBSNjF7EVK2K4Xfpm/mbBeG4AY1h4TAdBgNVHQ4EFgQU8uf/ND"
    + "Rt8cu+AwARVIGXPMfxGbQwDgYDVR0PAQH/BAQDAgWgMAwGA1UdEwEB/wQCMAAwHQYD"
    + "VR0lBBYwFAYIKwYBBQUHAwEGCCsGAQUFBwMCMEkGA1UdIARCMEAwNAYLKwYBBAGyMQ"
    + "ECAgcwJTAjBggrBgEFBQcCARYXaHR0cHM6Ly9zZWN0aWdvLmNvbS9DUFMwCAYGZ4EM"
    + "AQIBMIGEBggrBgEFBQcBAQR4MHYwTwYIKwYBBQUHMAKGQ2h0dHA6Ly9jcnQuc2VjdG"
    + "lnby5jb20vU2VjdGlnb1JTQURvbWFpblZhbGlkYXRpb25TZWN1cmVTZXJ2ZXJDQS5j"
    + "cnQwIwYIKwYBBQUHMAGGF2h0dHA6Ly9vY3NwLnNlY3RpZ28uY29tMB8GA1UdEQQYMB"
    + "aCCiouY291bnQubHmCCGNvdW50Lmx5MIIB9AYKKwYBBAHWeQIEAgSCAeQEggHgAd4A"
    + "dQBGpVXrdfqRIDC1oolp9PN9ESxBdL79SbiFq/L8cP5tRwAAAXJwTJ0kAAAEAwBGME"
    + "QCIEErTN/aGJ8LV9brGklKeGAXMg1EN/FUxXDu13kNfXhcAiBrKMYe+W4flPyuLNm5"
    + "jp6FJwtUTZPNpZ+TmM40dRdwjQB0AN+lXqtogk8fbK3uuF9OPlrqzaISpGpejjsSwC"
    + "BEXCpzAAABcnBMncsAAAQDAEUwQwIfEYSpsSDtKpmj9ZmRWsx73G622N74v09JDjzP"
    + "bkg9RQIgUelIqSwqu69JanH7losrqTTsjwNv+3QJBNJ6GxJKkh0AdgBvU3asMfAxGd"
    + "iZAKRRFf93FRwR2QLBACkGjbIImjfZEwAAAXJwTJ0YAAAEAwBHMEUCIQCMBaaQAoua"
    + "97R+z2zONMUq1XsDP5aoAiutZG4XxuQ6wAIgW1p6XS3az4CCqjwbDKxL9qEnw8fWd+"
    + "yLx2skviSsTS0AdwApeb7wnjk5IfBWc59jpXflvld9nGAK+PlNXSZcJV3HhAAAAXJw"
    + "TJ1PAAAEAwBIMEYCIQDg1YFbJPPKDIyrFZJ9rtrUklkh2k/wpgwjDuIp7tPtOgIhAL"
    + "dZl9s/qISsFm2E64ruYbdE4HKR1ZJ0zbIXOZcds7XXMA0GCSqGSIb3DQEBCwUAA4IB"
    + "AQB2Ar1h2X/S4qsVlw0gEbXO//6Rj8mTB4BFW6c5r84n0vTwvA78h003eX00y0ymxO"
    + "i5hkqB8gd1IUSWP1R1ijYtBVPdFi+SsMjUsB5NKquQNlWpo0GlFjRlcXnDC6R6toN2"
    + "QixJb47VM40Vmn2g0ZuMGfy1XoQKvIyRosT92jGm1YcF+nLEHBDr+89apZ8sUpFfWo"
    + "AnCom+8sBGwje6zP10eBbprHyzM8snvdwo/QNLAzLcvVNKP+Sr4H7HKzec3g1+THI0"
    + "M72TzoguJcOZQEI6Pd+FIP5Xad53rq4jCtRGwYrsieH49a3orBnkkJvUKni+mtkxMb"
    + "PTJ7eeMmX9g/0h"
};

CountlyConfig countlyConfig = new CountlyConfig(getApplicationContext(), COUNTLY_APP_KEY, COUNTLY_SERVER_URL);
countlyConfig.enablePublicKeyPinning(certificates);
Countly.sharedInstance().init(countlyConfig);
```

In case you get a `CertificateException` with `"Public keys didn't pass checks"` that means the certificate or public key for the reached server did not match to any one of the provided ones. Usually, it means that your provided certificate is wrong.

In case you still have issues, have a look [here](https://support.countly.com/hc/en-us/articles/9290669873305#h_01HDNJK8PAE5GEQWRFDS4KD6S6).

### Custom SSL Socket Factory

If your app must route the SDK's traffic through your own TLS provider, for example a FIPS 140-3 validated cryptographic module, or must enforce a specific TLS protocol version or cipher suite, you can provide your own `SSLSocketFactory` during initialization. The SDK then uses it for all of its HTTPS requests, which covers session, event, remote config, feedback, rating, content availability, health check, and preflight requests.

```java
SSLSocketFactory sslSocketFactory = myTlsProvider.createSocketFactory();

CountlyConfig countlyConfig = new CountlyConfig(getApplicationContext(), COUNTLY_APP_KEY, COUNTLY_SERVER_URL);
countlyConfig.setCustomSSLSocketFactory(sslSocketFactory);
Countly.sharedInstance().init(countlyConfig);
```

Protocol and cipher suite restrictions must be applied inside the factory you supply, for example by wrapping it and calling `setEnabledProtocols` and `setEnabledCipherSuites` on every socket it creates, or through `SSLParameters`. The SDK applies the factory as it is. Passing a null value leaves the default behavior unchanged.

The following limits apply:

- The factory is used only for `https://` server URLs. It has no effect on a plain `http://` server URL.
- It takes precedence over public key and certificate pinning. When you provide both, the SDK uses your factory and does not apply its built-in pinning trust manager, so add pinning to your own factory if you need it.
- It does not cover the WebView that renders content, Feedback Widgets, and rating widgets, because the Android WebView uses its own network stack. It also does not cover push notification image downloads.

### UI and Intent Security

The SDK opens links and shows WebView-based UI for several features. The following configuration options let you harden and, where needed, disable this behavior. Each option is documented in full in its feature section:

- **Additional push intent redirection checks** - enable `CountlyConfigPush.enableAdditionalIntentRedirectionChecks()` so a notification action is only dispatched when the intent's target package and class are allow-listed. See [Additional Intent Redirection checks](../android-26-1.md#additional-intent-redirection-checks).
- **Allowed intent schemes** - restrict which URI schemes links may open through `ACTION_VIEW`. Available for push notifications ([Push Notifications](../android-26-1.md#additional-intent-redirection-checks), `CountlyConfigPush.setAllowedIntentSchemes(List)`) and for content and Feedback Widget overlays ([Content Deep Links](../android-26-1.md#deep-links), `content.setAllowedIntentSchemes(List)`). When left empty, any scheme except the known-dangerous ones ("file", "content", "javascript", "jar") is allowed.
- **Disabling WebView-based UI** - call `config.disableWebView()` to stop the SDK from ever creating or showing a WebView, covering the Content overlay, Feedback Widgets, and the rating popup. See [Display Options](../android-26-1.md#display-options).
- **Disabling console logging in production** - call `config.disableSDKLoggingInProduction()` to keep the SDK's logcat output disabled in non-debuggable builds, even when logging is enabled. See [SDK Logging](../android-26-1.md#sdk-logging).
- **Handling content links in your app** - provide `content.setContentUrlHandler(ContentUrlHandler)` so your app routes links opened from the content and Feedback Widget web view instead of the SDK handing them to an `ACTION_VIEW` intent. See [Handling Links in Your App](../android-26-1.md#handling-links-in-your-app).

#### Recommended Security Settings

If you want the recommended hardening without setting each option by hand, you can apply it in a single call. On the main config object, this disables all WebView-based UI and keeps console logging off in production, non-debuggable builds:

```java
countlyConfig.enableRecommendedSecuritySettings();
```

Use this only when your app does not use the SDK's Content, Feedback Widget, or rating widget UI, because the call disables that UI. If your app does use it, set the individual options you need instead.

Push notifications have their own call, which enables the additional intent redirection checks and allow-lists the activity classes your notifications may open:

```java
List<String> allowedClassNames = new ArrayList<>();
allowedClassNames.add("ly.count.android.demo.MainActivity");

CountlyConfigPush countlyConfigPush = new CountlyConfigPush(this)
  .enableRecommendedSecuritySettings(allowedClassNames);
CountlyPush.init(countlyConfigPush);
```

> [!WARNING]
> Provide every activity your notifications may open, using fully qualified class names. When the list is empty, every matching notification click is rejected.

### Using Proguard

The Countly Android SDK does not require specific proguard exclusions and can be fully obfuscated.

If you are using the Huawei Push Kit for Push Notifications, make sure to add these recommended proguard rules

```java
-ignorewarnings
-keepattributes *Annotation*
-keepattributes Exceptions
-keepattributes InnerClasses
-keepattributes Signature
-keepattributes SourceFile,LineNumberTable
-keep class com.huawei.hianalytics.**{*;}
-keep class com.huawei.updatesdk.**{*;}
-keep class com.huawei.hms.**{*;}
```

For the most up-to-date Huawei Push Kit proguard rules recommendations, have a look [here](https://developer.huawei.com/consumer/en/doc/HMSCore-Guides/android-config-obfuscation-scripts-0000001050176973).

More info about proguard, obfuscation, and code shrinking can be found [here](https://developer.android.com/studio/build/shrink-code#keep-code).
