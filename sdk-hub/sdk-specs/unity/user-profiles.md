---
title: "Unity > User Profiles"
id: 360037813851
url: https://support.countly.com/hc/en-us/articles/360037813851-Unity
section: "SDK Specs"
edited_at: 2026-12-28T10:31:56Z
page: ../unity.md
---

## User Profiles

> [!NOTE]
> The User Profiles feature is available in [Countly Enterprise](https://countly.com/enterprise) and built-in [Flex](https://countly.com/flex).

User Profiles is a tool for identifying users, their devices, event timelines, and application crash information. It may contain any information you collect or that is collected automatically by the Countly SDK.

You may send user-related information to Countly and let the Countly Dashboard show and segment this data. You may also send a notification to a group of users. For more information about User Profiles, review [this documentation](https://support.countly.com/hc/en-us/articles/4403281285913-User-Profiles)

### Setting User Properties

In the SDK, the typical workflow involves using the following methods to provide information about the current user:

```csharp
// Provide multiple properties at once within a dictionary
Countly.Instance.UserProfile.SetProperties(Dictionary <string, object> userProperties);

// Provide single user property as key and value
Countly.Instance.UserProfile.SetProperty(string key, object value);
```

These methods allow you to set predefined fields or any custom fields you wish to include. While saving User Profile data by calling `Countly.Instance.UserProfile.Save()` is not mandatory, if required manually saving User Profile data by that call can still be applied. Recorded User Profile data is automatically sent when:

- An event is recorded
- A session update occurs
- The device ID changes
- The app goes to the background

The keys for predefined user data fields are as follows:

| Key | Type | Description |
|---|---|---|
| name | string | User's full name |
| username | string | User's nickname |
| email | string | User's email address |
| organization | string | User's organization name |
| phone | string | User's phone number |
| picture | string | URL to avatar or profile picture of the user |
| gender | string | User's gender as M for male and F for female |
| byear | int | User's year of birth as integer |

Using "" for strings will effectively delete that property.

You may use any key values to store and display on your Countly backend for custom user properties. **Note: Keys with . or $ symbols will have those symbols removed.**

#### Recording Custom Values

Both methods can be used to record custom User Profile data. Example usage would be:

```csharp
// Record the User Profile data by SetProperty method
    Countly.Instance.UserProfile.SetProperty("ExampleKey", "ExampleValue");
    // Send recorded value to the server manually if needed
    Countly.Instance.UserProfile.Save();
        
    // Create a Dictionary for SetProperties method
    Dictionary<string, object> userProperties = new Dictionary<string, object>
    {
      { "ExampleKey2", "ExampleValue2" }
    };
    // Record the User Profile data by SetProperties method
    Countly.Instance.UserProfile.SetProperties(userProperties);
    // Send recorded value to the server manually if needed
    Countly.Instance.UserProfile.Save();
```

#### Recording Predefined Values

In the same way as recording custom User Profile data, both methods can be used again to record predefined User Profile data. Example usage would be:

```csharp
// Record single User Profile data by SetProperty method
    Countly.Instance.UserProfile.SetProperty("name", "Albert Einstein");
    // Send recorded value to the server manually if needed
    Countly.Instance.UserProfile.Save();
    
// Create a Dictionary containing User Profile data
    Dictionary<string, object> userProperties = new Dictionary<string, object>
    {
      { "name", "Albert Einstein" },
      { "username", "albert" },
      { "email", "info@albert.einstein" },
      { "organization", "Theoretical Physics Institute" },
      { "phone", "90 123 456 7890" },
      { "picture", "https://ExamplePictureUrl.org/geniuses/Albert_Einstein.jpg" },
      { "gender", "M" },
      { "byear", 1879 }
    };
    // Record the User Profile data by SetProperties method
    Countly.Instance.UserProfile.SetProperties(userProperties);
    // Send recorded value to the server manually if needed
    Countly.Instance.UserProfile.Save();
```

It's also possible to record custom and predefined data within the same dictionary in a single call. Example usage would be:

```csharp
// Record both custom and predefined values
    Dictionary<string, object> userProperties = new Dictionary<string, object>
    {
      // User values
      { "name", "Marie Curie" },
      { "username", "marie" },
      { "email", "info@marie.curie" },
      { "organization", "Institute of Radium" },
      { "phone", "90 987 654 3210" },
      { "picture", "https://ExamplePictureUrl.org/geniuses/Marie_Curie.jpg" },
      { "gender", "F" },
      { "byear", 1867 },
      // Custom values
      { "fieldOfStudy", "Radioactivity" },
      { "nobelPrizes", new List<string> { "Physics 1903", "Chemistry 1911" } },
      { "discovery", "Polonium and Radium" }
    };
    // Record the values with SetProperties call
    Countly.Instance.UserProfile.SetProperties(userProperties);
    // Send recorded value to the server manually if needed
    Countly.Instance.UserProfile.Save();
```

### Setting User Picture

As mentioned above SDK allows you to set the user's picture URL along with other details using both `SetProperties` and `SetProperty` methods.

Example usage would be:

```csharp
// Set User Picture with SetProperty method
    Countly.Instance.UserProfile.SetProperty("picture", "https://ExamplePictureUrl.org/geniuses/Ada_Lovelace.jpg");
    // Send recorded value to the server manually if needed
    Countly.Instance.UserProfile.Save();

    //Create a dictionary that contains picture URL data
    Dictionary<string, object> userProperties = new Dictionary<string, object>
    {
      { "picture", "https://ExamplePictureUrl.org/geniuses/Alan_Turing.jpg" }
    };
    // Set the user profile picture using the SetProperties method
    Countly.Instance.UserProfile.SetProperties(userProperties);
// Send recorded value to the server manually if needed
    Countly.Instance.UserProfile.Save();
```

### Modifying Data

You may also manipulate your custom data values in different ways, such as incrementing the current value on a server or storing an array of values under the same property.

You will find the list of available manipulations below:

```csharp
// Increment custom property value by 1
Countly.Instance.UserProfile.Increment("used");

// Increment custom property value by provided value
Countly.Instance.UserProfile.IncrementBy("used", 2);

// Save maximal value between existing and provided
Countly.Instance.UserProfile.SaveMax("highscore", 300);

// Save minimal value between existing and provided
Countly.Instance.UserProfile.SaveMin("best_time", 60);
  
// Multiply custom property value by the provided value
Countly.Instance.UserProfile.Multiply("used", 3);

// Removes existing property from the array
Countly.Instance.UserProfile.Pull("type", "remove");

// Insert value to the array, which can have duplicates
Countly.Instance.UserProfile.Push("force", "add");

// Insert value to the array of unique values
Countly.Instance.UserProfile.PushUnique("single", "unique");

// Set value if it does not exist yet
Countly.Instance.UserProfile.SetOnce("tag", "test");

// Send provided values to server
Countly.Instance.UserProfile.Save();
```

Apart from updating a single property in one request, modifying multiple (unique) properties in one request is possible. For example, this enables incrementing HighScore and multiplying BestTime in the same request. Similarly, it's possible to record any number of modified requests and save them all together in one single request instead of multiple requests.

You can change the same property more than once before you save. The SDK combines repeated calls of the same method: increments add up, multiplications multiply, `SaveMax` and `SaveMin` keep the highest and the lowest value, `SetOnce` keeps the first value, and `Push`, `PushUnique` and `Pull` collect all values. If you call different methods for the same property, the SDK sends the changes one after the other, in the order of your calls. If you set a property more than once, the latest value counts.

Example:

```csharp
Countly.Instance.UserProfile.IncrementBy("HighScore", 90);
Countly.Instance.UserProfile.Multiply("BestTime", 20);
Countly.Instance.UserProfile.Save();
```

### Consent

This feature requires`Users`consent. If consent is required and not given, recording user profile information will not be possible.
