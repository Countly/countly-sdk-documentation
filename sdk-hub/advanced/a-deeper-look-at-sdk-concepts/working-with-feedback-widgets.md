---
title: "A Deeper Look at SDK Concepts > Working with Feedback Widgets"
id: 9290669873305
url: https://support.countly.com/hc/en-us/articles/9290669873305-A-Deeper-Look-at-SDK-Concepts
section: "Advanced"
edited_at: 2026-11-30T13:15:48Z
page: ../a-deeper-look-at-sdk-concepts.md
---

## Working with Feedback Widgets

Most SDKs provide an easy way to display a widget on the screen. But if you have an elaborate logic which needs you to check and select among multiple widgets that can not be satisfied with the convenience methods SDKs offer manual methods for you to achieve that too.

You can present any widget you want in 3 steps:

1. Downloading the list of available widgets from the server
2. Selecting a widget from that list
3. Displaying the selected widget

Most of the SDKs provides a method to fetch the widget list from the server and another method for you to present a widget from that list. You can refer to each SDK's respective documentation to check the exact method calls and examples:

### Interpreting Retrieved Feedback Widget Lists

When working with feedback widgets, at some point, the available feedback widget list has to be retrieved from the Countly server. The SDK will expose a method for that, and it will be named similar to `getAvailableFeedbackWidgets`. The return value will be a list of objects that describe the available widgets. The objects will have the following fields, the brackets contain their key in the retrieved JSON:

- widget id (_id)- This is the respective widget ID that you can also see in your dashboard.
- widget type (type)- This describes the widget type. It would be either 'nps,' 'survey', or 'rating'.
- widget name (name)- This is the widget name from your dashboard.
- widget tags (tg)- This is an Array of String tag values from the widget creation (this would be an empty Array if no tags were assigned).
- appearance information (appearance)- (not exposed in all SDKs) This is some UI information about the widget (currently, only rating and survey widgets would have these values).

In our Web SDK, you would not receive a parsed result. Instead, you would receive the JSON as it would be returned from the server. The returned array would look something like the following:

```json
[
   {
      "_id":"614811419f030e44be07d82f",
      "type":"rating",
      "appearance":{
         "position":"mleft",
         "bg_color":"#fff",
         "text_color":"#ddd",
         "text":"Feedback"
      },
      "tg":["startPage"],
      "name":"Leave us a feedback"
   },
   {
      "_id":"614811419f030e44be07d839",
      "type":"nps",
      "name":"One response for all",
      "tg":[]
   },
   {
      "_id":"614811429f030e44be07d83d",
      "type":"survey",
      "appearance":{
         "position":"bLeft",
         "show":"uSubmit",
         "color":"#0166D6",
         "logo":null,
         "submit":"Submit",
         "previous":"Previous",
         "next":"Next"
      },
      "name":"Product Feedback example",
      "tg":[]
   }
]
```

### Reporting a Feedback Widget Manually

This guide will go into the reporting of feedback widgets ([nps](https://support.countly.com/hc/en-us/articles/30243413088921), [surveys](https://support.countly.com/hc/en-us/articles/30243310651289) (Countly 26.01 and earlier) [surveys](https://support.countly.com/hc/en-us/articles/30537166942620) (Countly 27.0 and later), and [ratings](https://support.countly.com/hc/en-us/articles/30243440966041) (Countly 26.01 and earlier) [ratings](https://support.countly.com/hc/en-us/articles/30535855337756) (Countly 27.0 and later)) manually. It will give more context into how the widget data should be interpreted and how the response should be structured when reporting back to the SDK. Also, it must be noted that not all SDKs contain the functionality to do manual feedback widget reporting.

The SDK should provide 3 calls to perform this process:

1. A call to fetch the widget list from the server.
2. A call to fetch a single widget's data from the server.
3. A call to report a single widget to the server.

The widget list received would be a JSON array of objects corresponding to the widgets. By selecting one of these objects (widgets) and providing it in the second call developer can fetch its data from the server. When receiving the data, it would be packaged in a JSON type object. Their structure would slightly differ depending on the type of widget being reported.

In case of a survey, widget data would look something like this:

```json
{
   "_id":"601345cf5e313f747656c241",
   "app_id":"5e3356e07b96b63120334842",
   "name":"Survey name",
   "questions":[
      {
         "type":"multi",
         "question":"Multi answer question",
         "required":true,
         "choices":[
            {
               "key":"ch1611875792-0",
               "value":"Choice A"
            },
            {
               "key":"ch1611875792-1",
               "value":"Choice B"
            },
            {
               "key":"ch1611875792-2",
               "value":"Choice C"
            },
            {
               "key":"ch1611875792-3",
               "value":"Choice D"
            }
         ],
         "randomize":false,
         "id":"1611875792-0"
      },
      {
         "type":"radio",
         "question":"Radio button question",
         "required":false,
         "choices":[
            {
               "key":"ch1611875792-0",
               "value":"First"
            },
            {
               "key":"ch1611875792-1",
               "value":"Second"
            },
            {
               "key":"ch1611875792-2",
               "value":"Third"
            },
            {
               "key":"ch1611875792-3",
               "value":"Fourth"
            }
         ],
         "randomize":false,
         "id":"1611875792-1"
      },
      {
         "type":"text",
         "question":"Text input question",
         "required":true,
         "id":"1611875792-2"
      },
      {
         "type":"dropdown",
         "question":"Question with a dropdown",
         "required":false,
         "choices":[
            {
               "key":"ch1611875792-0",
               "value":"Value 1"
            },
            {
               "key":"ch1611875792-1",
               "value":"Value 2"
            },
            {
               "key":"ch1611875792-2",
               "value":"Value 3"
            }
         ],
         "randomize":false,
         "id":"1611875792-3"
      },
      {
         "type":"rating",
         "question":"Rating type question",
         "required":false,
         "id":"1611875792-4"
      }
   ],
   "msg":{
      "thanks":"Thanks for your feedback!"
   },
   "appearance":{
      "show":"uClose",
      "position":"bLeft",
      "color":"#2eb52b"
   },
   "type":"survey"
}
```

In case of an NPS widget, the JSON internally would look something like this:

```json
{
   "_id":"60186d8b3687037dbb058d80",
   "app_id":"5e3356e07b96b63120334842",
   "name":"test3",
   "msg":{
      "mainQuestion":"How likely are you to recommend this product to a friend?",
      "followUpAll":"",
      "followUpPromoter":"We're glad you like us. What do you like the most about our product?",
      "followUpPassive":"Thank you for your feedback. How can we improve your experience?",
      "followUpDetractor":"We're sorry to hear it. What would you like us to improve on?",
      "thanks":"Thanks for your feedback!"
   },
   "followUpType":"score",
   "appearance":{
      "show":"uSubmit",
      "color":"#027aff",
      "style":"full"
   },
   "type":"nps"
}
```

And in case of a rating widget, it would look something like this:

```json
{
 "_id":"62222d125852e20462481193",
 "popup_header_text":"What&#39;s your opinion about this page?",
 "popup_comment_callout":"Add comment",
 "popup_email_callout":"Contact me via e-mail",
 "popup_button_callout":"Submit feedback",
 "popup_thanks_message":"Thank you for your feedback",
 "trigger_position":"mright",
 "trigger_bg_color":"13B94D",
 "trigger_font_color":"FFFFFF",
 "trigger_button_text":"Feedback",
 "target_devices":{
 "phone":true,
 "desktop":true,
 "tablet":true
 },
 "target_page":"all",
 "target_pages":["/"],
 "is_active":"true",
 "hide_sticker":false,
 "app_id":"12345687af5c256b91a6345f",
 "contact_enable":"true",
 "comment_enable":"true",
 "trigger_size":"m",
 "type":"rating",
 "ratings_texts":[
 "Very dissatisfied",
 "Somewhat dissatisfied",
 "Neither satisfied Nor Dissatisfied",
 "Somewhat Satisfied",
 "Very Satisfied"
 ],
 "status":true,
 "targeting":null,
 "ratingsCount":116,
 "ratingsSum":334
}
```

These describe all server-side configured information that would be used to visualize a widget manually. Starting from some style and color-related fields and, finally all questions and their potential answers. In the case of surveys, it also shows the required id's to report survey results.

When reporting these widget's results manually, the filled-out response is reported through the segmentation field of the reporting event. So depending on the type of widget you are reporting, you have to construct a **widgetResult** object, specific to that widget, which would then be utilized in the third call that has been mentioned at the top of this section. In this third call, the developer is expected to provide the widget object obtained from the first call, the widget's data object that has been obtained from the second call, and a properly formed **widgetResult** object that has been created with respect to the type of widget that is being reported. More information on how to form this object is provided below.

#### Reporting NPS Widgets Manually

To report the results of an NPS widget manually, no information from the widget's data JSON is needed. These widgets can report only two pieces of information - an Integer **rating,** ranging from 0 to 10, and a String **comment**, representing the user's comment.

Therefore when reporting these results, you need to set two segmentation values, one with the key of "rating" and an Integer value and the other with the "comment" key and a String value.

##### Android Sample Code

The following sample code would report the result of an NPS widget:

```java
Countly.sharedInstance().feedback().getFeedbackWidgetData(chosenWidget, new RetrieveFeedbackWidgetData() {
    @Override public void onFinished(JSONObject retrievedWidgetData, String error) {
        Map<String, Object> segm = new HashMap<>();
        segm.put("rating", 3);//value from 0 to 10
        segm.put("comment", "Filled out comment");

        Countly.sharedInstance().feedback().reportFeedbackWidgetManually(widgetToReport, retrievedWidgetData, segm);
    }
});
```

##### Web Sample Code

The following code shows what the expected widgetResult objects look like for the NPS widget:

```javascript
var widgetResult = {
         rating: 3, // between 0 to 10
         comment: "any comment" // string
    };
```

#### Reporting Rating Widgets Manually

To report the results of a Rating widget manually, again, no information from the obtained widget data is needed. These widgets have similar reporting capabilities to NPS widgets. Similarly there would be an Integer **rating,** ranging from 1 to 5, and a String **comment**, representing the user's comment. Then, in addition to these, there would be an **email** String for the user email and a **contactMe** Boolean (true or false) if the user gave consent to be contacted again or not.

##### Web Sample Code

The following code shows what the expected widgetResult objects look like for the Rating widget:

```javascript
var widgetResult = {
         rating: 3, // between 1 to 5
         comment: "any comment", // string
         email: "email@any.mail", // string
         contactMe: true // boolean
    };
```

#### Reporting Survey Widgets Manually

To report survey widgets manually, an investigation of the widget data received from the second call is needed. Each question has a question type, and depending on the question type, the answer needs to be reported in a different way. Each question also has it's own ID, which needs to be used as part of the segmentation key when reporting the result.

The question id can be seen in the "id" field. For example, in the above posted survey JSON the first question has the ID of "1611875792-0". When trying to report the result for a question, **you would append "answ-" to the start of an ID** and then use that as a segmentation key. For example, for the first survey questions, you would have the result segmentation key of "answ-1611875792-0".

At the end, your widgetResult would look something like this (Web example):

```javascript
var widgetResult = {
       "answ-1602694029-0": "answer", // for text input fields
       "answ-1602694029-1": 7, // for rating picker
       "answ-1602694029-2": "ch1602694029-0", // there is a question with choices. It is a choice key
       "answ-1602694029-3": "ch1602694030-0,ch1602694030-1" // in case 2 choices selected
      };
```

The specific value would depend on the question type. Here is a description of how to report results for different question types:

**Multiple Answer Question**

It has the type "multi". In the question description, there is a field "choices," which describes all valid options and their keys.

Users can select any combination of all answers.

You would prepare the segmentation value by concatenating the keys of the chosen options and using a comma as the delimiter.

For example, the above survey has four options in its first question. If a user chooses the first, third, and fourth options as the result, the resulting value for the answer would be: "ch1611875792-0,ch1611875792-2,ch1611875792-3".

**Radio Buttons**

It has the type "radio". In the question description, there is a field "choices," which describes all valid options and their keys.

Only one option can be selected.

You would use the chosen options key value as the value for your result segmentation.

**Dropdown Value Selector**

It has the type "dropdown". In the question description, there is a field "choices," which describes all valid options and their keys.

Only one option can be selected.

You would use the chosen options key value as the value for your result segmentation.

**Text Input Field**

It has the type "text".

You would provide any String you want as the answer.

**Rating Picker**

It has the type "rating"

You would provide any Integer value from 1 to 10 as the answer.

##### Android Sample Code

The following sample code would go through all of the received Survey widgets questions and choose a random answer to every question. It then reports the results:

```java
Countly.sharedInstance().feedback().getFeedbackWidgetData(chosenWidget, new RetrieveFeedbackWidgetData() {
    @Override public void onFinished(JSONObject retrievedWidgetData, String error) {
        JSONArray questions = retrievedWidgetData.optJSONArray("questions");

        Map<String, Object> segm = new HashMap<>();
        Random rnd = new Random();

        //iterate over all questions and set random answers
        for (int a = 0; a < questions.length(); a++) {
            JSONObject question = null;
            try {
                question = questions.getJSONObject(a);
            } catch (JSONException e) {
                e.printStackTrace();
            }
            String wType = question.optString("type");
            String questionId = question.optString("id");
            String answerKey = "answ-" + questionId;
            JSONArray choices = question.optJSONArray("choices");

            switch (wType) {
                //multiple answer question
                case "multi":
                    StringBuilder sb = new StringBuilder();

                    for (int b = 0; b < choices.length(); b++) {
                        if (b % 2 == 0) {//pick every other choice
                            if (b != 0) {
                                sb.append(",");
                            }
                            sb.append(choices.optJSONObject(b).optString("key"));
                        }
                    }
                    segm.put(answerKey, sb.toString());
                    break;
                //radio buttons
                case "radio":
                //dropdown value selector
                case "dropdown":
                    int pick = rnd.nextInt(choices.length());
                    segm.put(answerKey, choices.optJSONObject(pick).optString("key"));//pick the key of random choice
                    break;
                //text input field
                case "text":
                    segm.put(answerKey, "Some random text");
                    break;
                //rating picker
                case "rating":
                    segm.put(answerKey, rnd.nextInt(10) + 1);//put a random rating from 1 to 10
                    break;
            }
        }

        Countly.sharedInstance().feedback().reportFeedbackWidgetManually(widgetToReport, retrievedWidgetData, segm);
    }
});
```
