---
title: "Windows (26.1) > User Profiles"
id: 32244401711516
url: https://support.countly.com/hc/en-us/articles/32244401711516-Windows-26-1
section: "SDK Archive"
edited_at: 2026-12-01T10:09:41Z
page: ../windows-26-1.md
---

## User Profiles

> [!NOTE]
> This feature is available with an [Enterprise Edition](http://count.ly/enterprise-edition) subscription. For information about User Profiles, review [this documentation](http://resources.count.ly/docs/user-profiles).

### Setting Predefined Values

The SDK allows you to upload specific data related to a user to the Countly server. You may set the following predefined data for a particular user:

- **Name**: Full name of the user.
- **Username**: Username of the user.
- **Email**: Email address of the user.
- **Organization**: Organization the user is working in.
- **Phone**: Phone number.
- **Picture**: Web-based Url for the user's profile.
- **Gender**: Gender of the user (use only single char like 'M' for Male and 'F' for Female).
- **BirthYear**: Birth year of the user.

You can save info about user tracking data is related to. Countly provides `Countly.UserDetails` an object that exposes user-related properties.

Changed values are cached locally and enqueued for sending automatically, as described in the section below. If you set value as `null`, you will delete the property.

Example:

```csharp
// set name to John
Countly.UserDetails.Name = "John";
// remove name
Countly.UserDetails.Name = null;
```

### Setting Custom Values

The SDK gives you the flexibility to send only the custom data to Countly servers, even when you do not want to send other user-related data.
You can provide custom properties for user using `Custom` object

```csharp
Countly.UserDetails.Custom.Add("city", "london");
```

### Setting User Picture

Additionally, you can upload a picture of the user to the server. Accepted picture formats are .png, .gif and .jpeg and picture will be resized to maximal 150x150 dimensions.

```csharp
Countly.UserDetails.UploadUserPicture(picture_stream);
```

**Note**: dots (.) and dollar signs ($) in key names will be stripped out.

### Saving User Details

User property changes are collected locally first, and they are enqueued for sending automatically under the following conditions:

- When an event is recorded.
- During an internal timer tick.
- When a session call is made.

If you want to enqueue the cached user detail changes right away, you can call `Save` manually:

```csharp
Countly.UserDetails.Name = "John";
Countly.UserDetails.Custom.Add("city", "London");

//enqueue the cached changes right away
Countly.UserDetails.Save();
```
