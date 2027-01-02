---
title: "A Deeper Look at SDK Concepts > Sessions"
id: 9290669873305
url: https://support.countly.com/hc/en-us/articles/9290669873305-A-Deeper-Look-at-SDK-Concepts
section: "Advanced"
edited_at: 2026-12-28T09:27:08Z
page: ../a-deeper-look-at-sdk-concepts.md
---

## Sessions

Session, in its most basic definition, is a group of interactions a user engages in your application/website in a given timeframe. It can be used to keep track of user-specific states like user identity, views, and events. Again, it can be seen as hits to the server by a single user, grouped in a certain way. Countly has a specific internal logic to group these hits and calls them as sessions.

In Countly, there are two main methods you can use to track sessions in your application or website. These are automatic session tracking and manual session tracking. They both obey the same session flow where a session starts with a “begin session” signal, a session is updated/extended with a “session duration” signal (which is configurable and by default is every 60 seconds), and a session end mark is given by “end session” signal. While the automatic session tracking follows this flow with a certain logic and triggers, as explained below, in the case of the manual tracking, the triggers are set by the developers who integrate the SDK into their application or website.

In automatic session tracking, sessions always start with a “begins session” signal when a user connects to your website/app, session is updated/extended by “session update” signal as long as the user is active and the session ends with an “end session” request when the app or site is closed.

However, for Web SDK, after the session has started, as long as the user is active (like clicking or scrolling through a page), the inactivity timer will be reset to its initial value (which is 20 minutes by default). This way, the inactivity timer will only start counting when a user is inactive for the last minute (this default value can be changed during the initialization.). And if the user stays inactive for the whole duration of the inactivity timer, only then, the session will come to an end.

In case a user becomes active just at the end of the inactivity timer or just at the end of the session, Countly servers provide a grace period to extend the session instead of terminating it. This “session cooldown” value is 15 seconds by default and can be changed from the Countly dashboard:

Go to **Management > Settings > API** and change **Session cooldown (seconds)**.

Go to **Manage > Operations > Settings**, open the **API** section, and change **Session cooldown**.

![A user who returns within the 15 second cooldown continues the same session. A user who returns after it starts a new session](https://support.countly.com/hc/article_attachments/32879253719580)

So if a user becomes active from inactivity at the end of the inactivity timer or opens your site/app again after closing it, as long as it is within the session cooldown time, the user session will be extended instead of the creation of a new session.

Another option you can change from your dashboard is the “maximal session duration”:

Go to **Management > Settings > API > Data limits** and change **Maximal Session Duration**.

Go to **Manage > Operations > Settings**, open the **API** section, and change **Max session duration** under **Limits**.

This is a limit for your session update signals, where, if you were updating your session in a longer time frame than this value (which is 24 hours by default), then Countly servers would cap them to this value. To provide a better session flow logic, as a tandem to the session update signal, the SDK also sends recorded events until that time as a request to the server, and these events are tied to the begin session signal coming before them.

You can see the sessions of a user in their profile, with the starting time, the duration, and the events of each session:

Open the profile of the user and go to **Session History**. Select a session to see its events.

Open the profile and stay on the **Activity** tab. Select a session in the list to see only its events.

So the total duration of a session will be calculated by summing up these session duration signals, and these signals would only be sent as long as the user is active or, if not, at least inactive while keeping the app/site open within the inactivity timer’s activity, for automatic session tracking.

Manual session tracking works on the same principle as the automatic tracking. However, the developer has total control over when and where to send “begin session,” “session update,” and “end session” signals. Also, other inner logic that is ingrained into automatic session tracking must be handled by the developer in order to achieve a proper integration. Which are:

- Sending metrics and location information with the begin session signal.
- Sending begin session only once per app use/ site visit
- Handling inactivity timer logic (optional, for web SDK)
- Sending session update signals with time elapsed regularly (with an internal logic).
- Sending end session signal at a proper occasion like tab or app close.

User metrics and location information should also be sent with the begin session signal. Things like an inactivity timer and other time-related matters have to be handled by the developer to record accurate session information, considering the limitations of the platform that they are working with and keeping in mind the behavior and the expectations of the Countly server.

It should also be kept in mind that, if consents are enabled and “session” consent was not provided, during the initialization, session tracking will not work.
