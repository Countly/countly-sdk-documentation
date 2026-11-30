---
title: "Java (23.10) > User Profiles"
id: 28213661170073
url: https://support.countly.com/hc/en-us/articles/28213661170073-Java-23-10
section: "SDK Archive"
edited_at: 2026-11-03T19:15:41Z
page: ../java-23-10.md
---

## User Profiles

For information about User Profiles, review [this documentation](http://resources.count.ly/docs/user-profiles). You can access user via `Countly.instance().user()` and you can edit and push changes by this call; `edit().commit()`

### Setting User Properties

#### Setting Custom Values

To set custom properties, call set(). To send modification operations, call the corresponding method:

```java
Countly.instance().user().edit()
  .set("mostFavoritePet", "dog")
  .inc("phoneCalls", 1)
  .pushUnique("tags", "fan")
  .pushUnique("skill", "singer")
  .commit();
```

#### Setting Predefined Values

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
Countly.instance().user().edit()
  .setName("Firstname Lastname")
  .setUsername("nickname")
  .setEmail("test@test.com")
  .setOrg("Tester")
  .setPhone("+123456789")
  .commit();
```

### Setting User Picture

You can either upload a profile picture by this call:

```
Countly.instance().user().edit().setPicture(byte[])
```

or you can provide a picture url or local file path to set (only JPG, JPEG files are supported by the Java SDK):

```
Countly.instance().user().edit().setPicturePath(String)
```

### User Property Modificators

Here is the list of property modificators:

```java
//set a custom property
Countly.instance().user().edit().set("money", 1000);
//increment age by 1
Countly.instance().user().edit().inc("money", 50);
//multiply money with 2
Countly.instance().user().edit().mul("money", 2);
//save maximum value
Countly.instance().user().edit().max("score", 400);
//save minimum value
Countly.instance().user().edit().min("time", 60);
//add property to array which can have unique values
Countly.instance().user().edit().pushUnique("currency", "dollar");
//add property to array which can be duplicate
Countly.instance().user().edit().push("currency", "dollar");
//remove value from array
Countly.instance().user().edit().pull("currency","dollar");
//commit changes
Countly.instance().user().edit().commit();
```
