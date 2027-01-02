---
title: "Unity > Adding the SDK to the Project"
id: 360037813851
url: https://support.countly.com/hc/en-us/articles/360037813851-Unity
section: "SDK Specs"
edited_at: 2026-12-28T10:31:56Z
page: ../unity.md
---

## Adding the SDK to the Project

Download the Unity package from [GitHub](https://github.com/Countly/countly-sdk-unity/releases) and import it into your project.

To import the package (right click on **Assets** => **Import Package** => **Custom Package** => **Path_To_Package**) and leave all the files checked because we need to import all the files in the package.

![The Import Unity Package window with every item of the Countly folder checked, a short note on what each folder is for, and the Import button highlighted](https://support.countly.com/hc/article_attachments/32878207366684)

This SDK uses the **Newtonsoft Json** package internally and it is required for the SDK to work.

Since Unity version 2020 this package is added to your project automatically by Unity. For versions before that, (2018 and 2019) you have to install this package in the project manually.

To check whether your project has the package:

1. Go to **Window > Package Manager**. In Unity 6.1 and later, go to **Window > Package Management > Package Manager**.
2. Show the packages that are **In Project**, and look for **Newtonsoft Json**.

If it is not in the list, open the `Packages/manifest.json` file of your project. Add this line as the first entry of `"dependencies"`, and save the file:

```json
"com.unity.nuget.newtonsoft-json": "3.0.2",
```

Unity then installs the package, and it appears in the Package Manager.
