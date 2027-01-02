---
title: "A Deeper Look at SDK Concepts > Push Notifications"
id: 9290669873305
url: https://support.countly.com/hc/en-us/articles/9290669873305-A-Deeper-Look-at-SDK-Concepts
section: "Advanced"
edited_at: 2026-12-28T09:27:08Z
page: ../a-deeper-look-at-sdk-concepts.md
---

## Push Notifications

### How to Acquire Service Account File

For Firebase Cloud Messaging (FCM) integration, you need a **service account file** to authenticate your requests. Follow these steps to acquire the file:

#### 1. Navigate to Google Cloud Console

- Open [Google Cloud Console](https://console.cloud.google.com/).
- Ensure you are logged in with the Google account that has access to your Firebase project.

#### 2. Select Your Project

- From the **Project Selector** dropdown in the top navigation bar, select your Firebase project.

#### 3. Access Service Accounts

- In the left-hand navigation menu, go to **IAM & Admin Service Accounts**.
- Look for the service account named `firebase-adminsdk-random-characters@project-id.iam.gserviceaccount.com`.

#### 4. Create a Private Key

- Next to the service account, click the **Actions** menu (three dots).
- Select **Manage keys**.
- Click **Add Key** > **Create new key**.
- Choose the **JSON** format and confirm by clicking **Create**.

#### 5. Download and Secure the File

- The service account file will automatically download to your system as a `.json` file.
- **Important:** Store this file securely. Do not share it publicly or commit it to source control repositories.

### How to Acquire FCM Key (Legacy)

Google deprecated the legacy FCM APIs on June 20, 2023, and began to shut them down on July 22, 2024. The FCM server key belongs to those APIs, so do not use it anymore.

Use a service account file instead. See [How to Acquire Service Account File](../a-deeper-look-at-sdk-concepts.md#how-to-acquire-service-account-file). If your Countly server still has an FCM key, replace it with that file.
