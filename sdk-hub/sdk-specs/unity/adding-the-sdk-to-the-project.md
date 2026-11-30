---
title: "Unity > Adding the SDK to the Project"
id: 360037813851
url: https://support.countly.com/hc/en-us/articles/360037813851-Unity
section: "SDK Specs"
edited_at: 2026-11-30T13:15:38Z
page: ../unity.md
---

## Adding the SDK to the Project

Download the Unity package from [GitHub](https://github.com/Countly/countly-sdk-unity/releases) and import it into your project.

To import the package (right click on **Assets** => **Import Package** => **Custom Package** => **Path_To_Package**) and leave all the files checked because we need to import all the files in the package.

![Screenshot_2021-03-09_at_6.02.04_PM.png](https://support.countly.com/hc/article_attachments/4404570305433)

This SDK uses the **Newtonsoft Json** package internally and it is required for the SDK to work.

Since Unity version 2020 this package is added to your project automatically by Unity. For versions before that, (2018 and 2019) you have to install this package in the project manually.

One way to do Install the **Newtonsoft Json** package would be to use the built-in package manager. You would go to **Windows** => **Package Manager**. In there you would see something like this:![image-newtonsoft.png](https://support.countly.com/hc/article_attachments/6537960964505)

If the Newtonsoft Json package doesn't appear in the Package Manager, you can add it manually. To achieve this, you would need to add:

`"com.unity.nuget.newtonsoft-json": "3.0.2"`

This line, in the "**manifest.json**" file. After adding the line and saving it, the package would be added automatically. It should also appear in the Package Manager afterward.
