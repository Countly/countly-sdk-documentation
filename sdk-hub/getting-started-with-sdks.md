---
title: "Getting Started with SDKs"
id: 900000908046
url: https://support.countly.com/hc/en-us/articles/900000908046-Getting-Started-with-SDKs
section: "SDK Hub"
edited_at: 2026-12-28T08:34:21Z
---

# Getting Started with SDKs

If you are new to Countly this the perfect place to start your SDK journey. Follow through this document to choose and setup an SDK and start sending data to your server.

## Select an SDK

Countly provides various functionalities through different SDKs targeted for mobile, web, desktop, and server-to-server use cases. You should start by selecting an SDK that fits your goals first:

| SDK | Journeys | Analytics | Push Notifications | User Profiles | Crash Reports | A/B Testing | Feedback widgets |
|---|---|---|---|---|---|---|---|
| **Swift** | ● | ● | ● | ● | ● | ● | ● |
| **iOS** | ● | ● | ● | ● | ● | ● | ● |
| **Android** | ● | ● | ● | ● | ● | ● | ● |
| **Web** | ● | ● | ● | ● | ● | ● | ● |
| **Node.js** | - | ● | - | ● | ● | ● | - |
| **React Native** | ● | ● | ● | ● | ● | ● | ● |
| **Flutter** | ● | ● | ● | ● | ● | ● | ● |
| **Windows** | ● | ● | - | ● | ● | ● | ● |
| **C++** | - | ● | - | ● | ● | ● | ● |
| **Unity** | ● | ● | ● | ● | ● | ● | ● |
| **Java** | ● | ● | - | ● | ● | ● | ● |
| **GTM** | ● | ● | - | ● | ● | ● | ● |
| **Dart** | ● | ● | - | ● | ● | ● | ● |
| **HarmonyOS** | ● | ● | ● | ● | ● | ● | ● |

### Choosing Between the Swift and iOS SDKs

For Apple platforms, Countly has two SDKs: the [Swift SDK](https://support.countly.com/hc/en-us/articles/31734326636572) and the [iOS SDK](https://support.countly.com/hc/en-us/articles/360037753511). Both support iOS and iPadOS 15, tvOS 15, watchOS 9, macOS 12, and visionOS 1, and both can be called from Swift and Objective-C. Pick the one that fits your app:

|  | Swift SDK | iOS SDK |
|---|---|---|
| **Written in** | Swift, with an Objective-C interface | Objective-C, callable from Swift |
| **Install with** | Swift Package Manager | Swift Package Manager, CocoaPods, Carthage, or the source files |
| **Only in this SDK** | An API grouped by feature, a SwiftUI modifier for view tracking, several instances in one app, and a request queue kept in SQLite, so a crash or a forced quit loses nothing | Application Performance Monitoring, and crash reporting through PLCrashReporter |
| **Best for** | New apps, apps built with Swift or SwiftUI, and apps that send data to more than one app key or server | Apps that already use it, that need Application Performance Monitoring or PLCrashReporter, or that install with CocoaPods or Carthage |

Moving from the iOS SDK to the Swift SDK keeps the device ID, the cached remote config, and the queued requests. See [Moving from the iOS SDK](https://support.countly.com/hc/en-us/articles/31734326636572#h_01M74QBNDCM89BGKGSEE14515T).

Building with Flutter or React Native? Use that framework's SDK, which includes the iOS SDK.

## Acquiring Your Application Key and Server URL

For using an SDK you will need your Countly server URL and the app key of the Countly app you want to send data to:

**Acquiring the Application Key**

Also referred to as 'appKey' or 'app_key' as shorthand, the application key is used to identify the application for which the information will be gathered by the SDK. You receive this value by creating a new application in Countly and accessing it on its application management screen.

**Note:** Ensure you are using the App Key (found under **Management > ApplicationsManage > General > Projects**) and not the API Key. Entering the API Key will not work.

![The Applications page with the App Key of an application highlighted](https://support.countly.com/hc/article_attachments/24408114275612)

![The Projects page of Countly 27.0 with a project selected and its app key on the SDK keys card](https://support.countly.com/hc/article_attachments/32879253577372)

**Acquiring the Server URL**

This is the domain from which you are accessing your Countly server. During your SDK initialization, you'll see a config parameter called 'url', 'server url,' or a similar value that you need to fill in while configuring the SDK. You have to fill that value with the IP or hostname of your server. For example, if you have Countly installed on 192.168.1.1, then inside the SDK, you will need to write [https://192.168.1.1](https://192.168.1.1) , if the SSL configuration is complete, or [http://192.168.1.1](http://192.168.1.1) if there is no SSL configuration. If there is a server name associated with your IP, that server name may also be used instead (e.g. [https://countly.mycompany.com)](https://countly.mycompany.com).).

## Integrate an SDK

After deciding on which SDK to use and acquiring your app key, now you should continue with a basic integration to make further implementation as smooth as possible. Quick access documentation is perfect for this task:

- [Integrate an SDK](https://support.countly.com/hc/en-us/articles/21624628336028)

## Integrating with an AI Coding Agent

If an AI coding agent, such as Claude Code, Cursor, Codex, or GitHub Copilot, writes your code, give it the Countly SDK skill before you ask it to add Countly. The skill teaches the agent to design your data model first and write SDK calls second, so the data you collect can answer your product questions.

With the skill, the agent:

- asks which questions Countly must answer, such as where users drop off or whether paying users come back, and maps each one to the events, user properties, and views it needs
- decides how to identify users at login and logout before it writes any code
- keeps event keys, segmentation values, view names, and custom user properties within the Countly Server limits
- writes the tracking plan to `.countly/implementation-plan.json` and waits for your approval before it changes your code
- verifies the result against a checklist: sessions, events, login, views, crashes, and user properties

The skill covers web and mobile apps, including Flutter and React Native, and server-side integrations through the HTTP API. It is open source, in the [countly-sdk-skill](https://github.com/Countly/countly-sdk-skill) repository on GitHub.

### Installing the Skill

Select your agent:

**Claude Code**

Add the skill as a plugin:

```bash
/plugin marketplace add Countly/countly-sdk-skill
/plugin install countly-integration@countly
```

To share it with your team through your repository instead, copy the `skills/countly-integration` folder of the [countly-sdk-skill](https://github.com/Countly/countly-sdk-skill) repository into your project's `.claude/skills/` folder.

**Claude**

For Claude on the web and Claude Desktop, download [countly-integration.skill](https://github.com/Countly/countly-sdk-skill/raw/main/dist/countly-integration.skill) and upload it as a custom skill, as described in [Claude's help center](https://support.claude.com/en/articles/12512180).

**Cursor**

In your project folder, add the skill as a Cursor rule:

```bash
mkdir -p .cursor/rules
curl -fsSL https://raw.githubusercontent.com/Countly/countly-sdk-skill/main/dist/cursor/countly.mdc -o .cursor/rules/countly.mdc
```

**Codex**

In your project folder, add the skill to your `AGENTS.md` file:

```bash
curl -fsSL https://raw.githubusercontent.com/Countly/countly-sdk-skill/main/dist/AGENTS.md >> AGENTS.md
```

Other tools that read `AGENTS.md` pick it up the same way.

**GitHub Copilot**

In your project folder, add the skill to your Copilot instructions:

```bash
mkdir -p .github
curl -fsSL https://raw.githubusercontent.com/Countly/countly-sdk-skill/main/dist/copilot-instructions.md >> .github/copilot-instructions.md
```

**Other Agents**

[llms-full.txt](https://raw.githubusercontent.com/Countly/countly-sdk-skill/main/dist/llms-full.txt) holds the whole skill in one Markdown file. Add it to your agent's system prompt or project knowledge, or ask an agent that can read files: *"Read llms-full.txt and follow it before integrating Countly."*

### Asking Your Agent to Add Countly

Have your app key and server URL ready, then ask in your own words. You do not need to name the skill: the agent uses it when your request is about Countly or analytics. For example:

- *"Add Countly analytics to this app."*
- *"Track our checkout so we can see where users drop off."*
- *"Set up Countly so a user's anonymous activity joins their profile when they log in."*

The agent first asks about your questions and writes the plan, then writes the code once you approve it.

> [!NOTE]
> **Review What the Agent Writes**
>
> The skill makes the agent ask before it changes your code, but the result is yours. Review the plan and the code before you merge or release them.

### Using the Skill with the Countly MCP Server

The skill teaches your agent how to integrate Countly. The Countly MCP Server lets it read your Countly Server. Connect both when you can: the agent then takes your Server's limits and settings from the MCP Server instead of the defaults in the skill.

In Countly 27.0 and later, the built-in MCP Server also has a `plan_implementation` command. When it is connected, the skill writes the plan with that command, so the plan builds on the events your app already has. To connect the MCP Server, see [Connecting Countly to your AI Assistant](https://support.countly.com/hc/en-us/articles/26998738930972).

## Verify SDK-Server Connection

After integrating an SDK into your project, when you open your application or visit your website you should start seeing data flow into your server. If you experience any problems at this step you can check out our Validation FAQ:

- [Validate SDK Integration](https://support.countly.com/hc/en-us/articles/21273428876700-How-to-Validate-Your-Countly-SDK-Integration)

## Integration Strategy

Is it better to create a unique event for each user action or a universal event will be better? How to track multiple users on a single device? To answer these and many more implementation questions like these we have an integration strategy guide to help you design your tracking strategy:

- [Integration Strategy](https://support.countly.com/hc/en-us/articles/900002198983-Integration-Strategy-Overview)

## Feel Free to Reach Out

Do not forget to reach us out when you are in need. You can open a ticket if you are an Enterprise customer and for Countly Lite users (and for all Countliers) we have our Discord channel:

- [Countly Discord Channel](https://discord.gg/countly)
