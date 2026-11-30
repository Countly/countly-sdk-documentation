---
title: "Web analytics (JavaScript) > Other Features and Notes > Automatically Fill User Data"
id: 360037441932
url: https://support.countly.com/hc/en-us/articles/360037441932-Web-analytics-JavaScript
section: "SDK Specs"
edited_at: 2026-11-30T13:08:56Z
page: ../../web-analytics-javascript.md
---

### Automatically Fill User Data

In most cases, you won’t know anything about your users, yet you will still want to try to collect any data possible. We provide 2 helper methods for this exact reason.

#### Collect User Data From Filled Forms

This method will look into the forms filled out by your users and will try to gather data, such as names, email addresses, usernames, etc.
All forms will automatically be checked, but you have the option to provide a form element if you would like to collect data only from a specific form, or select a method multiple times for different forms. Also, if you are already providing data for users, then you would not want to overwrite it. You may set the second parameter as true to indicate that data found should be stored in custom properties.

**Asynchronous**

```javascript
//collect data from forms
Countly.q.push(['collect_from_forms']);

//collect data from specific form
Countly.q.push(['collect_from_forms', formElement]);

//collect from forms and report as custom user properties
Countly.q.push(['collect_from_forms', document, true]);
```

**Synchronous**

```javascript
//collect data from forms
Countly.collect_from_forms();

//collect data from specific form
Countly.collect_from_forms(formElement);

//collect from forms and report as custom user properties
Countly.collect_from_forms(document, true);
```

The SDK leaves sensitive data out:

- It never reads password fields, also ones the visitor revealed as text, fields whose `autocomplete` attribute marks a password, a one-time code or payment card data (`cc-` values), and values that contain a payment card number.
- Fields named or labelled like secrets, payment card, bank or identity data (for example password, pin, cvv, iban, ssn, passport or token) and hidden fields are read only when you mark them with a **cly_user_{key}** class.
- An email address is taken only from a field that holds one address, and a phone number only from a phone field (`type="tel"`, or named or labelled like phone, mobile, tel or cell) that holds a phone number. A field named like "number" is not taken as the phone; mark such a field with the **cly_user_phone** class.

If you would explicitly like to exclude some form input from being processed, just add the css class **cly_user_ignore** to that element, or to an element that contains several inputs. Oppositely, you may need to specify data from this input to be collected as the provided key by adding the prefixed css class **cly_user_{key}**. Therefore, if you would like to store data as a name, you should specify the **cly_user_name** css class. Unless you set the second parameter as true, only the keys name, username, email, organization, phone, picture, gender and byear are kept.

```javascript
<form method='post' name='test_form'>
  <!-- data will be checked in this input -->
  <p><input type="text" name="e" value="myemail@mydomain.com"></p>

  <!-- ignore this input -->
  <p><input type="text" name="e" value="notmyemail@notmydomain.com" class="cly_user_ignore"></p>

  <!-- ignore every input in this element -->
  <div class="cly_user_ignore">
    <p><input type="text" name="note" value="not for analytics"></p>
  </div>

  <!-- read this input as the phone number -->
  <p><input type="text" name="contact_number" value="+1 555 123 4567" class="cly_user_phone"></p>

  <!-- get customfield by class (kept when the second parameter is true) -->
  <p><input type="text" name="custom" id="custom" value="value" class="cly_user_key1"></p>

  <p><input id="submit-form" type="submit" value="Submit"></p>
</form>
```

#### Collect User Data From Facebook

If your website uses the Facebook JavaScript SDK, you may use this helper method to automatically collect user data from their Facebook accounts. Select the method right after Facebook SDK initialization and optionally set the object with custom properties and graph paths for values on where to receive them.

Here is an example how to receive data from Facebook, including locations and time zones as custom properties.

```javascript
<script src="https://connect.facebook.net/en_US/all.js"></script>
<script type="text/javascript">
FB.init({
  appId: '251676171676751',
  status: true,
  cookie: true,
  oauth: true
});

function CountlyGatherFBData(){
  Countly.collect_from_facebook({"location":"location.name", "tz":"timezone"});
};

FB.getLoginStatus(function(stsResp) {
  if(stsResp.authResponse) {
    CountlyGatherFBData();
  } else {
    FB.login(function(loginResp) {
      if(loginResp.authResponse) {
        CountlyGatherFBData();
      } else {
        alert('Please authorize this application to use it!');
      }
    });
  }
});
</script>
```
