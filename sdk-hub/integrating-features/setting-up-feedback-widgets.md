---
title: "Setting Up Feedback Widgets"
id: 28034439942172
url: https://support.countly.com/hc/en-us/articles/28034439942172-Setting-Up-Feedback-Widgets
section: "Integrating Features"
edited_at: 2026-11-12T08:18:56Z
---

# Setting Up Feedback Widgets

Feedback Widgets let you collect first-hand input from your users through three widget types: Surveys, NPS (Net Promoter Score®), and Ratings. You create and configure these widgets on your Countly Server, where you also define the conditions that decide **which** users are eligible to see them. When and where a widget actually appears is your call: you display it from your application by calling a single SDK method at the moment that suits your user experience.

> [!NOTE]
> The Feedback Widgets feature is available in [Countly Enterprise](https://count.ly/enterprise-edition) and as an add-on in [Flex](https://countly.com/flex).

For an overview of the Feedback features and guidance on choosing the right widget for each situation, have a look at the Feedback Overview:

- [Feedback Overview](https://support.countly.com/hc/en-us/articles/4652903481753)

## Creating Feedback Widgets

Before an SDK can display anything, the widget must exist on your Countly Server. Create the widget that fits your goal:

1. **Create a Survey**: In the Sidebar, go to **Feedback > Surveys > New Survey**. Surveys run on behavioral or user property segmentation and let you customize up to five questions. For detailed instructions, refer to the [Surveys documentation](https://support.countly.com/hc/en-us/articles/30243310651289).
2. **Create an NPS widget**: In the Sidebar, go to **Feedback > NPS > New NPS**. NPS widgets collect customer loyalty sentiment with a standardized score that is suitable for industry comparison. For detailed instructions, refer to the [NPS documentation](https://support.countly.com/hc/en-us/articles/30243413088921).
3. **Create a Rating widget**: In the Sidebar, go to **Feedback > Ratings > New Rating**. Ratings can be added to any page and incorporate a scale to answer a straightforward customer satisfaction question. For detailed instructions, refer to the [Ratings documentation](https://support.countly.com/hc/en-us/articles/30243440966041).

> [!NOTE]
> Each widget can carry its own availability conditions, such as targeting a specific platform or user segment. The Server applies these conditions to decide which widgets are returned to a given user, so a widget is presented only when its conditions are met.

## Integrating Feedback Widgets in SDKs

Displaying a widget with the SDKs is straightforward and requires just a single method call on most platforms. Please note that all functions must be called after initializing the SDK; otherwise, the call will not be executed successfully.

For the per-platform code that fetches and presents a widget, including Web, Android, iOS, Flutter, React Native, Java, and direct API calls, follow the Feedback Widgets section of the Interacting with Users quick access guide:

- [Interacting with Users](https://support.countly.com/hc/en-us/articles/21687198067484)

## Showing Surveys Through Journeys

If you would rather control widget timing from the Server without adding presentation code, you can let a Journey display a widget for you. Journeys engagement blocks can show feedback widgets, currently with Survey support only, triggered by the conditions and events you define.

In this no-code approach, you do not call the present methods above. Instead, your SDK enters the content zone, and the Server delivers the survey as part of the Journey when its triggers are met. You can create the survey directly while building the Journey, or reuse one you created in the Feedback section.

- [Integrating Journeys](https://support.countly.com/hc/en-us/articles/18995770340380)
- [Journeys Explained](https://support.countly.com/hc/en-us/articles/24680249071900)

## Current Limitations

A widget may not become available the instant its conditions are met. The Server can only mark a widget as eligible after it has received the data those conditions depend on, such as the platform or user properties. Because SDKs send most requests through a queue at regular intervals, there can be a short delay between a condition being satisfied and the matching widget being returned to the SDK.

> [!WARNING]
> Avoid requesting widgets in a tight loop. Frequent manual fetching increases server load and can lead to performance issues.

## Manual Control and Communication

The present and show methods above combine three steps for you: requesting the available widgets, selecting one, and displaying it. For custom client-side logic, most SDKs also expose these steps as separate methods, such as `getAvailableFeedbackWidgets` to fetch the list and `reportFeedbackWidgetManually` to submit a result with your own UI. For the exact method names and signatures on your platform, refer to the Feedback Widgets section of your respective SDK documentation.

To understand the SDK-Server communication behind feedback widgets, including why a delay can occur, you can check this article:

- [How SDKs Work](https://support.countly.com/hc/en-us/articles/21551709869980#h_01K01WG9E8EYYDF8DHYB0XAJZP)

For the full Feedback Widgets reference, check the SDK documentation of your platform:

- [Android](https://support.countly.com/hc/en-us/articles/360037754031#01HC29WEYDQWW3351APKG4219Q)
- [Swift](https://support.countly.com/hc/en-us/articles/31734326636572#h_01M74QBNFQ163TKXSDX07GAA4G)
- [iOS](https://support.countly.com/hc/en-us/articles/360037753511#h_01HAVHW0RRN4E332BBZ3TVDDPF)
- [Web](https://support.countly.com/hc/en-us/articles/360037441932#h_01HABTQ438JABXJNTKRC4T9QXV)
- [Flutter](https://support.countly.com/hc/en-us/articles/360037944212#h_01H930GAQ71TKNV8BD6Q0F4P8H)
- [React Native](https://support.countly.com/hc/en-us/articles/360037813231#h_01HAVQNJQS2ZB1K5WM9YA34TX9)
- [Java](https://support.countly.com/hc/en-us/articles/360037813891#01HD3Q7MES8WBFJXDP7CP6E5V2)
