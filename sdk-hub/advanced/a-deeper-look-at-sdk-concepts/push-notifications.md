---
title: "A Deeper Look at SDK Concepts > Push Notifications"
id: 9290669873305
url: https://support.countly.com/hc/en-us/articles/9290669873305-A-Deeper-Look-at-SDK-Concepts
section: "Advanced"
edited_at: 2026-12-01T16:19:35Z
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

This guide will show you how to acquire the FCM key of an existing project from your Firebase [console](https://console.firebase.google.com/):

At your console click on your application to open the popup with the settings icon and click on it.

![004.png](https://support.countly.com/hc/article_attachments/16073397282204)

This should open the project settings. Now, click on the "Cloud Messaging" section and you should be able to see "Cloud Messaging API (Legacy)" on your screen with a vertical "three dots icon" next to it.

![005.png](https://support.countly.com/hc/article_attachments/16073397286044)

Clicking on that icon should reveal a link called "Manage API in Google Cloud Console.", go ahead and click on it.

![006.png](https://support.countly.com/hc/article_attachments/16073397288476)

This will direct you to the "Cloud Messaging" API panel on Google Cloud Console. Now click on the "Enable" button to enable Legacy Cloud Messaging API.

![007.png](https://support.countly.com/hc/article_attachments/16073369069980)

After these steps, return back to the "Cloud Messaging" section of your project and reload it. Your FCM key should appear. Now, you can copy the "Server Key" and use it in your Countly server.

![008.png](https://support.countly.com/hc/article_attachments/16073369071900)
