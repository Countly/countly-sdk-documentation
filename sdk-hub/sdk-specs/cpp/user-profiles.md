---
title: "C++ > User profiles"
id: 4416163384857
url: https://support.countly.com/hc/en-us/articles/4416163384857-C
section: "SDK Specs"
edited_at: 2026-11-30T13:15:46Z
page: ../cpp.md
---

## User profiles

For information about User Profiles, review [this documentation](http://resources.count.ly/docs/user-profiles).

If a property is set as an empty string, it will be deleted from the user on the server side.

Call these methods after the SDK has started. Each call sends the given values to the server once.

### Setting Predefined Values

The Countly C++ SDK allows you to upload user specific data to your Countly server. You may set the data against predefined keys for a particular user.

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
| byear | string | User's year of birth as integer |

The SDK allows you to upload user details using the methods listed below.

Example:

```cpp
std::map<std::string, std::string> userdetail = { 
  {"name", "Full name"}, 
  {"username", "username123"},
  {"email", "useremail@email.com"},
  {"phone", "222-222-222"},
  {"picture", "https://example.com/avatar.jpg"},
  {"gender", "M"},
  {"byear", "1991"},
  {"organization", "Organization"},
};
cly::Countly::getInstance().setUserDetails(userdetail);
```

### Setting Custom Values

The SDK gives you the flexibility to send only the custom data to Countly servers, even when you don’t want to send other user-related data.

Example:

```cpp
std::map<std::string, std::string> userdetail = { 
  {"Height", "5.8"}, 
  {"Mole", "Lower Left Cheek"}
};

cly::Countly::getInstance().setCustomUserDetails(userdetail);
```

### Setting User Picture

The SDK allows you to set the user's picture URL along with other details using the methods listed below.

Example:

```cpp
std::map<std::string, std::string> userdetail = { 
  {"name", "Full name"}, 
  {"picture", "https://example.com/avatar.jpg"},
};

cly::Countly::getInstance().setUserDetails(userdetail);
```
