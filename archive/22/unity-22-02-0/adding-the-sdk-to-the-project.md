---
title: "Unity (22.02.0) > Adding the SDK to the project"
id: 13578391556121
url: https://support.countly.com/hc/en-us/articles/13578391556121-Unity-22-02-0
section: "SDK Archive"
edited_at: 2026-05-19T16:10:27Z
page: ../unity-22-02-0.md
---

## Adding the SDK to the project

Download the Unity package from [GitHub](https://github.com/Countly/countly-sdk-unity/releases) and import it into your project.

To import the package (right click on **Assets** => **Import Package** => **Custom Package** => **Path_To_Package**) and leave all the files checked because we need to import all the files in the package.

![Screenshot_2021-03-09_at_6.02.04_PM.png](https://support.countly.com/hc/article_attachments/27569575936412)

This SDK uses the **Newtonsoft Json** package internally and it is required for the SDK to work.

Since Unity version 2020 this package is added to your project automatically by Unity. For versions before that (2018 and 2019) you would have to install this package in the project manually.

One way to do Install the **Newtonsoft Json** package would be to use the built-in package manager. You would go to **Windows** => **Package Manager**. In there you would see something like this:![image-newtonsoft.png](https://support.countly.com/hc/article_attachments/27569563826076)
