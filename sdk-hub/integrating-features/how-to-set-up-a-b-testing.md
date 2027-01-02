---
title: "How to Set Up A/B Testing"
id: 22537294124444
url: https://support.countly.com/hc/en-us/articles/22537294124444-How-to-Set-Up-A-B-Testing
section: "Integrating Features"
edited_at: 2026-12-28T08:34:48Z
---

# How to Set Up A/B Testing

### What Is A/B Testing?

A/B testing feature lets you safely roll out features and optimize the user experience through controlled experiments. Using Remote Config feature under the hood, A/B testing let's you test different app behaviors or appearances across variants, then use the results to make smarter product decisions.

A/B testing helps you:

- Optimize user experience by understanding what your users prefer.
- Validate new features before rolling them out broadly.
- Reduce risk by testing changes on a smaller audience before applying them to everyone.

### Server Side Setup

An A/B testing experiment defines:

- Which users will be eligible/targeted (e.g., random split, specific segments, cohorts).
- How many user variants will be used.
- The goals that will be tracked to measure success.

You can follow [this guide](https://support.countly.com/hc/en-us/articles/4416496362393-A-B-Testing#h_01GBDCFNJ0TQKY0CHZPB35J0GG) for detailed steps on creating an experiment.

A/B Testing works with the help of Remote Config feature. While creating an A/B Testing experiment you will be asked to create a parameter and its variants (its competing values.)

Let's say now you have created a test with two variants (one is selected as control group) for the parameter `button_color`; blue (control) and green (variant A.) You can now move on to SDK integration to use those values and make your users participate in the test.

![Eligible users are a part of all users and are set in the Targeting step. Participants are the eligible users that your app enrolls. The server puts each participant in the control group or in a variant](https://support.countly.com/hc/article_attachments/32879255541276)

### SDK Integration

Make sure the SDK and SDK version you will use supports the A/B testing and Remote Config features. To configure the SDKs in the simplest manner, you can follow the quick access guide below to start up your A/B testing journey in the SDKs.

- [Integrating A/B Testing](https://support.countly.com/hc/en-us/articles/21729667311388)

The role of the SDK integration is to:

- **fetch** the Remote Config parameters (like `button_color`: blue)
- **enroll** the user to the experiment

Eligible users will get a variant of the parameter you have set in the experiment when Remote Config values are fetched by the SDK. Which variant the user will get (blue or green) is determined by the server alone. However if the user should participate (enroll) in the experiment is your decision.

Enrollment determines whether a user should be participating an experiment with the variant they received. You can enroll directly when the values are fetched or you can enroll any other time you like.

If you don't enroll an eligible user to an A/B test, that user will not participate in the experiment but will still receive the default parameter value.

SDK only fetches these values for you. Your app has the responsibility to use it for the desired effect.

For the full A/B Testing reference, check the SDK documentation of your platform:

- [Android](https://support.countly.com/hc/en-us/articles/360037754031#h_01HC29WSH81A3XXAQ8V2CJBTK6)
- [Swift](https://support.countly.com/hc/en-us/articles/31734326636572#h_01M74QBNFGGTS0ARF7DBG8AT2S)
- [iOS](https://support.countly.com/hc/en-us/articles/360037753511#h_01HAVHW0RRC18XJXE2N7R89CT0)
- [Web](https://support.countly.com/hc/en-us/articles/360037441932#h_01HABTQ438D3D1TEAHTRB8TG1M)
- [Flutter](https://support.countly.com/hc/en-us/articles/360037944212#h_01H930GAQ6KZKGR0NMP6QM2JW6)
- [Node](https://support.countly.com/hc/en-us/articles/360037442892#h_01HABTSEDGWZWG88ZMC5YAZY9G)
- [HarmonyOS](https://support.countly.com/hc/en-us/articles/27089854037276#h_01HND_ABTESTING)
- [Java](https://support.countly.com/hc/en-us/articles/360037813891#h_01HE7H1PHM3HJ82YDSYJWQZKNH)
