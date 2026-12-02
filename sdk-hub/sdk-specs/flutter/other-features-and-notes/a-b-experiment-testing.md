---
title: "Flutter > Other Features and Notes > A/B Experiment Testing"
id: 360037944212
url: https://support.countly.com/hc/en-us/articles/360037944212-Flutter
section: "SDK Specs"
edited_at: 2026-12-02T01:37:51Z
page: ../../flutter.md
---

### A/B Experiment Testing

#### Variant Level Control

> [!NOTE]
> **Platform Info**
> This feature is not supported in the Web platform.

##### Downloading

You can fetch a map of all A/B testing parameters (keys) and variants associated with it:

```java
Countly.instance.remoteConfig.testingDownloadVariantInformation((rResult, error){
  // do sth
})
```

You can provide a callback (which is optional) to be called when the fetching process ends. Depending on the situation, this would return a RequestResult enum (`success`, `networkIssue`, or `error`) as the first parameter and a String error as the second parameter if there was an error ("null" otherwise).

##### Accessing

When test variants are fetched, they are saved to the memory. If the memory is erased, you must fetch the variants again. So a common flow is to use the fetched values right after fetching them. To access all fetched values, you can use:

```java
await Countly.instance.remoteConfig.testingGetAllVariants()
```

This would return a Future\<Map\<String, List\<String>>> where a test's parameter is associated with all variants under that parameter. The parameter would be the key, and its value would be a String List of variants. For example:

```java
{
  "key_1" : ["variant_1", "variant_2"],
  "key_2" : ["variant_3"]
}
```

Or instead you can get the variants of a specific key:

```java
await Countly.instance.remoteConfig.testingGetVariantsForKey(String valueKey)
```

This would only return a Future\<List\<String>> of variants for that specific key. If no variants were present for a key, it would return an empty list. A typical result would look like this:

```java
["variant_1", "variant_2"]
```

##### Enrolling / Exiting

After fetching A/B testing parameters and variants from your server, you next would like to enroll the user to a specific variant. To do this, you can use the following method:

```java
Countly.instance.remoteConfig.testingEnrollIntoVariant(String keyName, String variantName, void Function(RequestResult, String?)? callback)
```

Here the 'valueKey' would be the parameter of your A/B test, and 'variantName' is the variant you have fetched and selected to enroll for. The callback function is optional and works the same way as explained above in the Fetching Test Variants section.

#### Experiment Level Control

> [!NOTE]
> **Platform Info**
> This feature is not supported in the Web platform.

##### Downloading

You can fetch information about the A/B tests in your server including test name, description and the current variant:

```java
Countly.instance.remoteConfig.testingDownloadExperimentInformation((rResult, error){
  // do sth
})
```

You can provide a callback (which is optional) to be called when the fetching process ends. Depending on the situation, this would return a RequestResult enum (`success`, `networkIssue`, or `error`) as the first parameter and a String error as the second parameter if there was an error ("null" otherwise).

##### Accessing

After fetching the experiment information the SDK saves it in the RAM, so if the memory is erased, you must fetch the information again. You can access this information through this call:

```java
await Countly.instance.remoteConfig.testingGetAllExperimentInfo()
```

This would return a Future\<Map\<String, ExperimentInformation>> where the keys are experiment IDs as String and the values are the ExperimentInformation Class which contains information about the experiment with that ID. This Class' structure is like this:

```java
class ExperimentInformation {
  // same ID as used in the map
  String experimentID;
  // the name of the experiment
  String experimentName;
  // the description of the experiment
  String experimentDescription;
  // the name of the currently assigned variant for this user (e.g., 'Control Group', 'Variant A')
  String currentVariant;
  // variant information for this experiment
  Map<String, Map<String, Object?>> variants;
}
```

So an example data structure you might get at the end would look something similar to this:

```java
{
  some_exp_ID: {
    experimentID: some_ID,
    experimentName: some_name,
    experimentDescription: some description,
    currentVariant: variant_name,
    variants: {
      Control Group: {
        key_1: val,
        key_2: val,
      },
      Variant A: {
        key_1: val,
        key_2: val,
      }
    }
  }
}
```

##### Enrolling / Exiting

To enroll a user into the A/B experiment using experiment ID, you use the following method:

```java
Countly.instance.remoteConfig.testingEnrollIntoABExperiment(String expID);
```

If you want to remove users from A/B experiment using experiment ID, you can use the following function:

```java
Countly.instance.remoteConfig.testingExitABExperiment(String expID);
```
