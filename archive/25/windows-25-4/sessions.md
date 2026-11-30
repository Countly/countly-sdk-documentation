---
title: "Windows (25.4) > Sessions"
id: 29588415869340
url: https://support.countly.com/hc/en-us/articles/29588415869340-Windows-25-4
section: "SDK Archive"
edited_at: 2026-08-14T06:14:48Z
page: ../windows-25-4.md
---

## Sessions

### Manual Sessions

After you have initiated the SDK, call `Countly.Instance.SessionBegin()` when you want to start tracking the user session. Usually, that is called in the entry point of the app.

Call `Countly.Instance.SessionEnd()` before the app is closed to mark the end of the apps session.

The SDK will send an update request every 60 seconds, to track how long the session is.

That time is tracked using an internal timer. Some usage scenarios (like using the SDK in a console application) can prevent the timer from working. In those circumstances, you can manually call `Countly.Instance.SessionUpdate(elapsedTime)` to track the passage of time. You should still call it about every minute.

```csharp
//start the user session
Countly.Instance.SessionBegin();

//end the user session
Countly.Instance.SessionEnd();

//update the session manually
int elapsedTime = 60;//elapsed time in seconds
Countly.Instance.SessionUpdate(elapsedTime);
```
