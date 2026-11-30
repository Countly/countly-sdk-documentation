---
title: "Xamarin.iOS > User Profiles"
id: 360037443392
url: https://support.countly.com/hc/en-us/articles/360037443392-Xamarin-iOS
section: "SDK Archive"
edited_at: 2023-09-30T18:48:21Z
page: ../xamarin-ios.md
---

## User Profiles

> [!NOTE]
> This feature is available with [Countly Enterprise](http://count.ly/enterprise-edition) subscription.

You can see detailed user information under User Profiles section of Countly Dashboard by recording user details. You can record default and custom properties of user details like this:

```csharp
//default properties
 
Countly.User.Name = "John Doe";
Countly.User.Username = "john";
Countly.User.Email = "johndoe@apple.com";
Countly.User.BirthYear = "1974";
Countly.User.Organization = "United States";
Countly.User.Gender = "F";
Countly.User.Phone = "+0123456789";
Countly.User.PictureURL = @"http://s12.postimg.org/qji0724gd/988a10da33b57631caa7ee8e2b5a9036.jpg";
Countly.User.PictureLocalPath = localImagePath;

//save
Countly.User.Save();
```

In addition, you can use custom user details modifiers like this:

```csharp
Countly.User.Set(@"key101", @"value101");
Countly.User.IncrementBy(@"key102", 5);
Countly.User.Multiply(@"key102", 2);
Countly.User.Max(@"key102", 30);
Countly.User.Min(@"key102", 20);
Countly.User.Push(@"key103", "a");
Countly.User.PushUnique(@"key104", @"uniqueValue");
Countly.User.Pull(@"key103", @"b");
Countly.User.Save();

//save
Countly.User.Save();
```
