---
title: "Unity 23.12 > User Profiles"
id: 15318025956508
url: https://support.countly.com/hc/en-us/articles/15318025956508-Unity-23-12
section: "SDK Archive"
edited_at: 2024-08-08T12:31:07Z
page: ../unity-23-12.md
---

## User Profiles

For information about User Profiles, review [this documentation](http://resources.count.ly/docs/user-profiles).

### Setting Predefined Values

The Countly Unity SDK allows you to upload specific data related to a user to the Countly server. You may set the following predefined data for a particular user:

- **Name**: full name of the user.
- **Username**: username of the user.
- **E-mail**: e-mail address of the user.
- **Organization**: organization the user is working in.
- **Phone**: phone number.
- **PictureUrl**: web-based URL for the user’s profile.
- **Gender**: gender of the user (use only single char like ‘M’ for Male and ‘F’ for Female).
- **BirthYear**: birth year of the user.

The SDK allows you to upload user details using the methods listed below.

Example:

```
CountlyUserDetailsModel userDetails = new CountlyUserDetailsModel(name: "Full Name", username: "username", email: "useremail@email.com", organization: "Organization", phone: "222-222-222", pictureUrl: "http://webresizer.com/images2/bird1_after.jpg", gender: "M", birthYear: "1986", null);
await Countly.Instance.UserDetails.SetUserDetailsAsync(userDetails);
```

### Setting Custom Values

The SDK gives you the flexibility to send only the custom data to Countly servers, even when you don’t want to send other user-related data. To achieve this, you can generate a custom data segment using a `Dictionary<string, object>`. You can leave all the parameters in the constructor as null and simply provide your custom data. This allows you to easily send your specific data to Countly servers without unnecessary steps.

Example:

```csharp
Dictionary<string, object> userDetails = new Dictionary<string, object>();
userDetails.Add("Height", "5.8");
userDetails.Add("Mole", "Lower Left Cheek");
Countly.Instance.UserDetails.SetCustomUserDetails(userDetails);
```

### Setting User Picture

The SDK allows you to set the user's picture URL along with other details using the methods listed below.

Example:

```
CountlyUserDetailsModel userDetails = new CountlyUserDetailsModel(name: "Full Name", username: "username", email: "useremail@email.com", organization: "Organization", phone: "222-222-222", pictureUrl: "http://webresizer.com/images2/bird1_after.jpg", gender: "M", birthYear: "1986", null);
await Countly.Instance.UserDetails.SetUserDetailsAsync(userDetails);
```

### Modifying Data

You may also perform different manipulations to your custom data values, such as incrementing the current value on a server or storing an array of values under the same property.

You will find the list of available manipulations below:

```java
//set one custom properties
await Countly.Instance.UserDetails.Set("test", "test");

//increment used value by 1
await Countly.Instance.UserDetails.Increment("used");

//increment used value by provided value
await Countly.Instance.UserDetails.IncrementBy("used", 2);

//multiply value by provided value
await Countly.Instance.UserDetails.Multiply("used", 3);

//save maximal value
await Countly.Instance.UserDetails.Max("highscore", 300);

//save minimal value
await Countly.Instance.UserDetails.Min("best_time",60);

//set value if it does not exist
await Countly.Instance.UserDetails.SetOnce("tag", "test");

//insert value to array of unique values
await Countly.Instance.UserDetails.PushUnique("type", new string[] { "morning" });

//insert value to array which can have duplicates
await Countly.Instance.UserDetails.Push("type", new string[] { "morning" });

//remove value from array
await Countly.Instance.UserDetails.Pull("type", new string[] { "morning" });

//send provided values to server
await Countly.Instance.UserDetails.SaveAsync()
```

In the end, always call `await Countly.Instance.UserDetails.SaveAsync();` to send them to the server.

Apart from updating a single property in one request, you can modify multiple (unique) properties in one single request. This way you can increment Weight and multiply Height in the same request. Similarly, you can record any number of modified requests and Save them all together in one single request instead of multiple requests.

Note that if you are going to modify multiple properties in one request, make sure your properties are unique, i.e. a property shouldn’t be modified more than once in a single request. However, if you record a property more than once, only the latest value will be posted to the server.

Example:

```csharp
Countly.Instance.UserDetails.Max("Weight", 90);
Countly.Instance.UserDetails.SetOnce("Distance", "10KM");
Countly.Instance.UserDetails.Push("Mole", new string[] { "Left Cheek", "Back", "Toe" });
await Countly.Instance.UserDetails.SaveAsync();
```

### Consent

This feature requires`User`consent. If consent is required and not given, it will not be possible to record user profile information.
