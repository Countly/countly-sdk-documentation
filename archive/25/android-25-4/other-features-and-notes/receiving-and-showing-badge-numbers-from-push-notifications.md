---
title: "Android (25.4) > Other Features and Notes > Receiving and Showing Badge Numbers from Push Notifications"
id: 25399944852892
url: https://support.countly.com/hc/en-us/articles/25399944852892-Android-25-4
section: "SDK Archive"
edited_at: 2026-11-03T19:15:29Z
page: ../../android-25-4.md
---

### Receiving and Showing Badge Numbers from Push Notifications

While showing badges isn't supported natively for versions before Android O, there are some devices and launchers that support it. Therefore, you may want to implement such a feature in your app. However, not all devices will support badges.

While creating a new message in the messaging overview and preparing its content, there is an optional prompt called "Add iOS badge". You may use this prompt to also send badges to Android devices.

![](https://archive.count.ly/images/guide/5fbc4a2-Ekran_Resmi_2017-01-27_07.15.34.png)

In order to receive this badge number in your application, you must subscribe to the broadcasts about received messages. There you will be informed about all received push notifications using Message and the bundle. The badge number is sent with the key "badge". You may use it to extract the badge number from the bundle received and then use it to display badge numbers with your implementation of choice.

In the example below, we use a badge library called [ShortcutBadger](https://github.com/leolin310148/ShortcutBadger), which is used for showing badge notifications on Android devices. You can reach instructions on how to implement it into your Android project [here](https://github.com/leolin310148/ShortcutBadger#usage).

```java
/** Register for broadcast action if you need to be notified when Countly message received */
messageReceiver = new BroadcastReceiver() {
  @Override
  public void onReceive(Context context, Intent intent) {
    Message message = intent.getParcelableExtra(CountlyMessaging.BROADCAST_RECEIVER_ACTION_MESSAGE);
    Log.i("CountlyActivity", "Got a message with data: " + message.getData());

    //Badge related things
    Bundle data = message.getData();
    String badgeString = data.getString("badge");
    try {
      int badgeCount = Integer.parseInt(badgeString);

      boolean succeded = ShortcutBadger.applyCount(getApplicationContext(), badgeCount);
      if(!succeded) {
        Toast.makeText(getApplicationContext(), "Unable to put badge", Toast.LENGTH_SHORT).show();
      }
    } catch (NumberFormatException exception) {
      Toast.makeText(getApplicationContext(), "Unable to parse given badge number", Toast.LENGTH_SHORT).show();
    }
  }
};
IntentFilter filter = new IntentFilter();
filter.addAction(CountlyMessaging.getBroadcastAction(getApplicationContext()));
registerReceiver(messageReceiver, filter);
```
