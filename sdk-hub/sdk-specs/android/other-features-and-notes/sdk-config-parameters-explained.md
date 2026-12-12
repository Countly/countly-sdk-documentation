---
title: "Android > Other Features and Notes > SDK Config Parameters Explained"
id: 360037754031
url: https://support.countly.com/hc/en-us/articles/360037754031-Android
section: "SDK Specs"
edited_at: 2026-12-04T09:19:53Z
page: ../../android.md
---

### SDK Config Parameters Explained

These are the methods that lets you set values in your Countly config object:

- **setContext(Context context)** - Mandatory. Sets Android context.
- **setServerURL(String serverURL)** - Mandatory. Sets the URL of the Countly server to submit data to.
- **setAppKey(String appKey)** - Mandatory. Sets the app key for the application being tracked.
- **setDeviceId(String deviceID)** - Sets the unique ID for the device the app is running on. Null means that Countly will use the random UUID generation method.
- **setStarRatingSessionLimit(int starRatingLimit)** - Sets the limit after how many sessions the automatic star rating dialog is shown.
- **setStarRatingCallback(StarRatingCallback starRatingCallback)** - Sets the callback function that will be called from the automatic star rating dialog.
- **setStarRatingTextTitle(String starRatingTextTitle)** - Sets the title text for the star rating dialogs.
- **setStarRatingTextMessage(String starRatingTextMessage)** - Sets the message text for the star rating dialogs.
- **setStarRatingTextDismiss(String starRatingTextDismiss)** - Sets the dismiss button text for the star rating dialogs.
- **setLoggingEnabled(boolean enabled)** - Enables or disables internal debugging logs.
- **crashes.enableCrashReporting()** - Enables uncaught crash reporting.
- **setGlobalViewSegmentation(Map\<String, Object> segmentation)** - Sets the global view segmentation to be added all views.
- **setAutomaticViewTrackingExclusions(Class[] exceptions)** - Sets activities to be excluded from automatic view tracking.
- **addCustomNetworkRequestHeaders(Map\<String, String> customHeaderValues)** - Adds custom header key/value pairs to each request.
- **setPushIntentAddMetadata(boolean enable)** - Enables or disables adding metadata to push intents.
- **setRequiresConsent(boolean shouldRequireConsent)** - Set if consent should be required.
- **setConsentEnabled(String[] featureNames)** - Sets which features are enabled in case consent is required.
- **setHttpPostForced(boolean isForced)** - Set the override for forcing to use HTTP POST for all connections to the server.
- **enableTemporaryDeviceIdMode()** - Enable temporary device ID mode.
- **setParameterTamperingProtectionSalt(String salt)** - Set parameter tampering protection salt.
- **setTrackOrientationChanges(boolean shouldTrackOrientation)** - Set track orientation changes.
- **enablePublicKeyPinning()** - Allows public key pinning by providing a list of SSL certificates.
- **enableCertificatePinning()** - Allows certificate pinning by providing a list of SSL certificates.
- **setShouldIgnoreAppCrawlers()** - Specifies if the Countly SDK should ignore app crawlers.
- **setAppCrawlerNames()** - Specifies the names of app crawlers to be ignored.
- **setEventQueueSizeToSend()** - Sets the threshold for event grouping.
- **enableManualSessionControl()** - Enables manual session control.
- **setUpdateSessionTimerDelay(int delay)** - Sets the interval for the automatic session update calls (min value 1 sec, max value 10 min).
- **setIfStarRatingDialogIsCancellable(boolean isCancellable)** - Sets if the star rating dialog is cancellable.
- **setIfStarRatingShownAutomatically(boolean isShownAutomatically)** - Sets if the star rating should be shown automatically.
- **setStarRatingDisableAskingForEachAppVersion(boolean disableAsking)** - Sets if the star rating is shown only once per app lifetime.
- **setApplication(Application application)** - Sets the link to the application class.
- **apm.enableAppStartTimeTracking()** - Enables the recording of the app start time.
- **setDisableLocation()** - Disables location tracking.
- **setLocation(String country_code, String city, String gpsCoordinates, String ipAddress)** - Sets location parameters.
- **setMetricOverride(Map\<String, String> providedMetricOverride)** - Sets the metrics you want to override or additional custom metrics you want to provide. For more information on this, check [here](../../android.md#custom-metrics).
- **apm.setAppStartTimestampOverride(long appStartTimestampOverride)** - Overrides the app start timestamp.
- **apm.enableManualAppLoadedTrigger()** - Enables manual trigger of the moment when the app has finished loading.
- **apm.enableForegroundBackgroundTracking()** - Enables automatic control of triggers.
- **setLogListener(ModuleLog.LogCallback logCallback)** - Adds a log callback that duplicates all logs done by the SDK.
- **setMaxRequestQueueSize(int newMaxSize)** - Sets the new maximum size for the request queue.
- **setDirectAttribution(String campaignType, String campaignData)** - Reports direct user attribution.
- **setIndirectAttribution(Map\<String, String> attributionValues)** - Reports indirect user attribution.
- **disableGradualRequestCleaner()** - When enabled, all overflowing requests are removed at once instead of in batches.
- **setUserProperties(Map\<String, Object> userProperties)** - Provides user properties that would be sent as soon as possible.
- **setUseSerialExecutor(boolean useSerial)** - to select immediate requests' executor type.
- **setWebviewDisplayOption(WebViewDisplayOption)** - to control how Content and Feedback Widgets are displayed.

  - **IMMERSIVE** (default): Full-screen display (except cutouts).
  - **SAFE_AREA**: Omits status bar, navigation bar and cutouts when displaying WebView.
- **enableExplicitStorageMode()** - If this mode is enabled then the SDK not write the request and event queues to disk until the explicit write signal is given.
- **setRequestTimeoutDuration(int requestTimeoutDuration)** - Set the request's timeout duration in seconds. Mininum is 1 second, default is 30 seconds.
- **disableStoringDefaultPushConsent()** - Disable storing the default push consent on initialization. By default, if consent is required and push consent is not set, the SDK was storing push consent as false on initialization.
- **disableViewRestartForManualRecording()** - To disable auto close/restart behavior of manual views on app background/foreground actions.
- **disableSDKLoggingInProduction()** - Keeps the SDK's console (logcat) logging disabled in production (non-debuggable) builds, even when logging is enabled. Does not affect a registered log listener.
- **disableWebView()** - Disables all WebView-based UI in the SDK (Content overlay, Feedback Widgets, and the rating popup). WebView UI is enabled by default.
- **content.setAllowedIntentSchemes(List\<String> allowedIntentSchemes)** - Restricts which URI schemes content and Feedback Widget overlay links may open. Empty (the default) allows any scheme except the known-dangerous ones.
- **setCustomSSLSocketFactory(SSLSocketFactory sslSocketFactory)** - Provides a custom `SSLSocketFactory` that the SDK uses for all of its HTTPS requests. Takes precedence over public key and certificate pinning. For more information on this, check [here](../../android.md#custom-ssl-socket-factory).
- **enableRecommendedSecuritySettings()** - Applies the recommended security hardening in a single call: disables all WebView-based UI and keeps console logging off in production, non-debuggable builds. For more information on this, check [here](../../android.md#recommended-security-settings).
- **content.setContentUrlHandler(ContentUrlHandler contentUrlHandler)** - Provides a handler that is called when a link is opened from the content or Feedback Widget web view, so your app can route it instead of the SDK opening it. For more information on this, check [here](../../android.md#handling-links-in-your-app).
- **enableClearStoredDeviceId()** - Clears the device ID stored by a previous run during initialization, so the SDK uses the device ID given in the config or generates a new one. Meant for development and testing. For more information on this, check [here](../../android.md#clearing-the-stored-device-id).
- **disableHealthCheck()** - Disables the health check request that the SDK sends once per initialization. For more information on this, check [here](../../android.md#health-check).
- **setMetricProvider(MetricProvider metricProvider)** - Provides your own values for individual device metrics. For more information on this, check [here](../../android.md#custom-metrics).
- **enableRequestCompression()** - Sends request bodies gzip-compressed to servers that accept them. For more information on this, see Request Compression.
- **content.disableAutoContentTriggers()** - Stops the SDK from asking for the content of a journey or a campaign right after the action that starts it. For more information on this, see Content Triggers.
