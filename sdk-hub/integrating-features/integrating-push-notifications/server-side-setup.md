---
title: "Integrating Push Notifications > Server Side Setup"
id: 26328315198620
url: https://support.countly.com/hc/en-us/articles/26328315198620-Integrating-Push-Notifications
section: "Integrating Features"
edited_at: 2026-12-28T10:31:43Z
page: ../integrating-push-notifications.md
---

### Server Side Setup

To send push notifications to Android devices, you need a [Firebase project](https://console.firebase.google.com/) with your Android app registered and the Firebase Cloud Messaging API (V1) enabled. Countly uses the FCM HTTP v1 API, which requires a **Service Account JSON** file from your Firebase project.

1. Open the [Firebase Console](https://console.firebase.google.com/) and select your project.
2. Go to **Project Settings** (gear icon) > **Service accounts** tab.
3. Click **Generate new private key** and confirm. A JSON file will be downloaded - store it securely.
4. Ensure that the **Firebase Cloud Messaging API (V1)** is enabled for your project. You can verify this in the [Google Cloud Console API Library](https://console.cloud.google.com/apis/library/fcm.googleapis.com).
5. In the Countly Dashboard, navigate to **Management > Applications > Your App > Push NotificationsManage > General > Projects > Your project > Push Settings**. Upload the Service Account JSON file under **Android (Google FCM)**for **Android** and click **Save changesSave credentials**.

> [!WARNING]
> **Important:** Do not confuse `google-services.json` (used by the client SDK in your app) with the **Service Account JSON** (used by the server to send notifications). They are different files. The Service Account JSON is the one downloaded from the *Service accounts* tab in the Firebase Console.

To send push notifications to iOS devices, you need an active [Apple Developer Account](https://developer.apple.com/account). Countly supports two authentication methods for APN: **Auth Key (.p8)** and **Certificate (.p12)**. We strongly recommend using the Auth Key approach - it does not expire, works for both sandbox and production environments, and is simpler to manage.

**Auth Key (.p8) - Recommended**

1. Sign in to the [Apple Developer Portal](https://developer.apple.com/account) and navigate to **Certificates, Identifiers & Profiles > Keys**.
2. Click the **+** button to create a new key. Enable **Apple Push Notifications service (APNs)**, give it a name, and click **Register**.
3. Download the `.p8` file. **You can only download this file once**, so store it securely.
4. Note the **Key ID** (shown on the key details page), your **Team ID** (found under *Membership Details*), and the **Bundle ID** of your app.
5. In the Countly Dashboard, go to **Management > Applications > Your App > Push NotificationsManage > General > Projects > Your project > Push Settings**. Upload the `.p8` file, and fill in the Key ID, Team ID, and Bundle ID fields. Click **Save changesSave credentials**.

> [!NOTE]
> Countly will validate the credentials by initiating a test connection to APN. If validation fails, double-check that the Key ID, Team ID, and Bundle ID are correct.

**Certificate (.p12)**

If you need to use the certificate-based approach, you will need a **Universal (Sandbox & Production)** push certificate exported as a `.p12` file **without a password**.

1. In the [Apple Developer Portal](https://developer.apple.com/account), navigate to **Certificates, Identifiers & Profiles > Certificates**.
2. Click **+** and choose **Apple Push Notification service SSL (Sandbox & Production)**.
3. Select the App ID for your application and follow the wizard to generate the certificate.
4. Download the certificate and install it in your Keychain.
5. In Keychain Access, find the certificate, expand it to reveal the private key, select both, right-click and choose **Export 2 items...** as a `.p12` file. **Do not set a password**.
6. Upload the `.p12` file to the Countly Dashboard under **Management > Applications > Your App > Push NotificationsManage > General > Projects > Your project > Push Settings**.

> [!WARNING]
> **Note:** Certificates expire after one year and must be renewed. Auth Keys do not expire. Countly does not support development-only certificates - always use a Universal (Sandbox & Production) certificate.

To send push notifications to Huawei devices, you need a [Huawei AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html) project with Push Kit enabled.

1. Sign in to [Huawei AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html), select your project, and navigate to **Grow > Push Kit**.
2. Enable **Push Kit** if it is not already enabled.
3. Navigate to **Project settings > General information** to find your **App ID** and **App Secret** (under *App information*).
4. In the Countly Dashboard, navigate to **Management > Applications > Your App > Push NotificationsManage > General > Projects > Your project > Push Settings**. Enter the App ID and App Secret under **Android (Huawei Push Kit)**for **Huawei** and click **Save changesSave credentials**.

To send push notifications to websites, Countly uses the standard Web Push service of each browser, authenticated with a VAPID key pair. You do not need an account with a push provider: Countly generates the keys for you. Web push needs Countly 26.10 or later, set up in the new dashboard.

1. In the Countly Dashboard, go to **Manage > Projects**, select your project and open its **Settings**. Under **Push Settings**, click **Configure** next to **Web Push (VAPID)**.
2. Enter a **Contact (VAPID subject)**: a `mailto:` address or an `https://` URL the push services can use to reach you.
3. Click **Generate keypair**, then **Download keys** and store the file securely.
4. Click **Save credentials**.
5. Click **Copy public key**. You will give this VAPID public key to the Web SDK in the SDK side setup.

> [!WARNING]
> **Important:** The private key cannot be recovered from the dashboard after you save. If it is lost, or if you generate new keys, existing subscribers stop receiving notifications until they visit your site again: with the new public key set as `push_vapid_public_key`, the Web SDK moves returning visitors who allowed notifications to the new key.
