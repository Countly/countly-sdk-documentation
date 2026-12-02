---
title: "Android > Other Features and Notes > A/B Testing Variant Information"
id: 360037754031
url: https://support.countly.com/hc/en-us/articles/360037754031-Android
section: "SDK Specs"
edited_at: 2026-12-02T01:37:46Z
page: ../../android.md
---

### A/B Testing Variant Information

You can access all the A/B test variants for your Countly application within your mobile app. This information can be useful while testing your app with different variants. There are four calls you can use for downloading, accessing, and enrolling for your variants.

#### Downloading Test Variants

You can download a map of all A/B testing parameters (keys) and variants associated with it:

```java
Countly.sharedInstance().remoteConfig().testingDownloadVariantInformation(RCVariantCallback completionCallback)
```

You can provide an RCVariantCallback (which is optional) to be called when the fetching process ends. Depending on the situation, this would return a RequestResult Enum (Success, NetworkIssue, or Error) as the first parameter and a String error as the second parameter if there was an error ("null" otherwise). A sample usage would be like this:

```java
Countly.sharedInstance().remoteConfig().testingDownloadVariantInformation(new RCVariantCallback() {
  @Override
  public void callback(RequestResult result, String error) {
    if (result == RequestResult.Success) {
      // do sth after the success
    } else {
      // do sth after failure
    }
  }
});
```

#### Accessing Fetched Test Variants

When test variants are downloaded, they are saved to the memory. If the memory is erased, you must download the variants again. So a common flow is to use the fetched values right after fetching them. To access all fetched values, you can use:

```java
Countly.sharedInstance().remoteConfig().testingGetAllVariants()
```

This would return a Map\<String, String[]> where a test's parameter is associated with all variants under that parameter. The parameter would be the key, and its value would be a String Array of variants. For example:

```java
{
  "key_1" : ["variant_1", "variant_2"],
  "key_2" : ["variant_3"]
}
```

Or instead you can get the variants of a specific key:

```java
Countly.sharedInstance().remoteConfig().testingGetVariantsForKey(String valueKey)
```

This would only return a String Array (String[]) of variants for that specific key. If no variants were present for a key, it would return an empty array. A typical result would look like this:

```java
["variant_1", "variant_2"]
```

#### Enrolling For a Variant

After fetching A/B testing parameters and variants from your server, next you would like to enroll the user to a specific variant. To do this, you can use the following method:

```java
Countly.sharedInstance().remoteConfig().testingEnrollIntoVariant(String keyName, String variantName, RCVariantCallback completionCallback)
```

Here the 'valueKey' would be the parameter of your A/B test, and 'variantName' is the variant you have fetched and selected to enroll for. The RCVariantCallback callback function is optional and works the same way as explained above in the Downloading Test Variants section.

#### Accessing Experiment Information

You can also download the information of all A/B testing experiments, such as their names, descriptions, and variants, and read it after the download finishes:

```java
Countly.sharedInstance().remoteConfig().testingDownloadExperimentInformation(new RCVariantCallback() {
  @Override
  public void callback(RequestResult result, String error) {
    if (result == RequestResult.Success) {
      Map<String, ExperimentInformation> experiments = Countly.sharedInstance().remoteConfig().testingGetAllExperimentInfo();
    }
  }
});
```

Each `ExperimentInformation` holds the experiment's ID, name, description, current variant, and variants. Like the calls above, these calls are meant for testing your A/B tests, not for production use.
