---
title: "Android (25.4) > Other Features and Notes > SDK Config Parameters Explained"
id: 25399944852892
url: https://support.countly.com/hc/en-us/articles/25399944852892-Android-25-4
section: "SDK Archive"
edited_at: 2026-11-03T19:15:29Z
page: ../../android-25-4.md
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
- **enableCrashReporting()** - Enables uncaught crash reporting.
- **setViewTracking(boolean enable)** - Enables or disables automatic view tracking.
- **setAutoTrackingUseShortName(boolean enable)** - Enables or disables the use of short names for automatic activity tracking.
- **setAutomaticViewSegmentation(Map\<String, Object> segmentation)** - Sets the automatic view segmentation.
- **setAutoTrackingExceptions(Class[] exceptions)** - Sets activities to be excluded from automatic view tracking.
- **addCustomNetworkRequestHeaders(Map\<String, String> customHeaderValues)** - Adds custom header key/value pairs to each request.
- **setPushIntentAddMetadata(boolean enable)** - Enables or disables adding metadata to push intents.
- **setRemoteConfigAutomaticDownload(boolean enabled, RemoteConfigCallback callback)** - If enabled, automatically downloads the newest remote config values.
- **setRequiresConsent(boolean shouldRequireConsent)** - Set if consent should be required.
- **setConsentEnabled(String[] featureNames)** - Sets which features are enabled in case consent is required.
- **setHttpPostForced(boolean isForced)** - Set the override for forcing to use HTTP POST for all connections to the server.
- **enableTemporaryDeviceIdMode()** - Enable temporary device ID mode.
- **setCrashFilterCallback(CrashFilterCallback callback)** - Set crash filter callback.
- **setParameterTamperingProtectionSalt(String salt)** - Set parameter tampering protection salt.
- **setTrackOrientationChanges(boolean shouldTrackOrientation)** - Set track orientation changes.
- **setRecordAllThreadsWithCrash()** - Set record all threads with crash.
- **setEnableAttribution()** - Enables or disables attribution.
- **enablePublicKeyPinning()** - Allows public key pinning by providing a list of SSL certificates.
- **enableCertificatePinning()** - Allows certificate pinning by providing a list of SSL certificates.
- **setShouldIgnoreAppCrawlers()** - Specifies if the Countly SDK should ignore app crawlers.
- **setAppCrawlerNames()** - Specifies the names of app crawlers to be ignored.
- **setEventQueueSizeToSend()** - Sets the threshold for event grouping.
- **enableManualSessionControl()** - Enables manual session control.
- **setCustomCrashSegment()** - Sets custom crash segmentation information to be added to all recorded crashes.
- **setRecordAllThreadsWithCrash()** - Sets record all threads with crash.
- **checkForNativeCrashDumps(boolean checkForDumps)** - Set the check for native crash dumps.
- **setUpdateSessionTimerDelay(int delay)** - Sets the interval for the automatic session update calls (min value 1 sec, max value 10 min).
- **setCountlyStore(CountlyStore store)** - Sets the Countly store for use during testing.
- **setDisableUpdateSessionRequests(boolean disable)** - Disables periodic session time updates.
- **setIfStarRatingDialogIsCancellable(boolean isCancellable)** - Sets if the star rating dialog is cancellable.
- **setIfStarRatingShownAutomatically(boolean isShownAutomatically)** - Sets if the star rating should be shown automatically.
- **setStarRatingDisableAskingForEachAppVersion(boolean disableAsking)** - Sets if the star rating is shown only once per app lifetime.
- **setApplication(Application application)** - Sets the link to the application class.
- **apm.enableAppStartTimeTracking()** - Enables the recording of the app start time.
- **setDisableLocation()** - Disables location tracking.
- **setLocation(String country_code, String city, String gpsCoordinates, String ipAddress)** - Sets location parameters.
- **setMetricOverride(Map\<String, String> providedMetricOverride)** - Sets the metrics you want to override or additional custom metrics you want to provide. For more information on this, check [here](../../android-25-4.md#custom-metrics).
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
