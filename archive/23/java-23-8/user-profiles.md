---
title: "Java (23.8) > User Profiles"
id: 25060385136921
url: https://support.countly.com/hc/en-us/articles/25060385136921-Java-23-8
section: "SDK Archive"
edited_at: 2023-11-10T11:54:16Z
page: ../java-23-8.md
---

## User Profiles

For information about User Profiles, review [this documentation](http://resources.count.ly/docs/user-profiles)

### Setting Predefined Values

The Countly Java SDK allows you to upload specific data related to a user to the Countly server. You may set the following predefined data for a particular user:

- **Name**: Full name of the user.
- **Username**: Username of the user.
- **Email**: Email address of the user.
- **Organization**: Organization the user is working in.
- **Phone**: Phone number.
- **Picture**: Picture path for the user’s profile.
- **Gender**: Gender of the user (use only single char like ‘M’ for Male and ‘F’ for Female).
- **BirthYear**: Birth year of the user.

The SDK allows you to upload user details using the methods listed below.

To set standard properties, call respective methods of `UserEditor`:

```java
Countly.api().user().edit()
  .setName("Firstname Lastname")
  .setUsername("nickname")
  .setEmail("test@test.com")
  .setOrg("Tester")
  .setPhone("+123456789")
  .commit();
```

### Setting Custom Values

To set custom properties, call set(). To send modification operations, call the corresponding method:

```java
Countly.api().user().edit()
  .set("mostFavoritePet", "dog")
  .inc("phoneCalls", 1)
  .pushUnique("tags", "fan")
  .pushUnique("skill", "singer")
  .commit();
```
