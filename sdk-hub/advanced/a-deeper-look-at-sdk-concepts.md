---
title: "A Deeper Look at SDK Concepts"
id: 9290669873305
url: https://support.countly.com/hc/en-us/articles/9290669873305-A-Deeper-Look-at-SDK-Concepts
section: "Advanced"
edited_at: 2026-11-11T08:46:01Z
---

<h1 id="h_01HABT18WSGG477SSMB4BGB04K">Sessions</h1><p>Session, in its most basic definition, is a group of interactions a user engages in your application/website in a given timeframe. It can be used to keep track of user-specific states like user identity, views, and events. Again, it can be seen as hits to the server by a single user, grouped in a certain way. Countly has a specific internal logic to group these hits and calls them as sessions.</p><p>In Countly, there are two main methods you can use to track sessions in your application or website. These are automatic session tracking and manual session tracking. They both obey the same session flow where a session starts with a “begin session” signal, a session is updated/extended with a “session duration” signal (which is configurable and by default is every 60 seconds), and a session end mark is given by “end session” signal. While the automatic session tracking follows this flow with a certain logic and triggers, as explained below, in the case of the manual tracking, the triggers are set by the developers who integrate the SDK into their application or website.</p><p>In automatic session tracking, sessions always start with a “begins session” signal when a user connects to your website/app, session is updated/extended by “session update” signal as long as the user is active and the session ends with an “end session” request when the app or site is closed.</p><p>However, for Web SDK, after the session has started, as long as the user is active (like clicking or scrolling through a page), the inactivity timer will be reset to its initial value (which is 20 minutes by default). This way, the inactivity timer will only start counting when a user is inactive for the last minute (this default value can be changed during the initialization.). And if the user stays inactive for the whole duration of the inactivity timer, only then, the session will come to an end.</p><p>In case a user becomes active just at the end of the inactivity timer or just at the end of the session, Countly servers provide a grace period to extend the session instead of terminating it. This “session cooldown” value is 15 seconds by default and can be changed from the Countly dashboard under the settings section:</p><p><img src="https://support.countly.com/hc/article_attachments/9291005248537" alt="001.png"></p><p>So if a user becomes active from inactivity at the end of the inactivity timer or opens your site/app again after closing it, as long as it is within the session cooldown time, the user session will be extended instead of the creation of a new session.</p><p>Another option you can change from your dashboard’s settings section is the “maximal session duration”:</p><p><img src="https://support.countly.com/hc/article_attachments/9291007294617" alt="002.png"></p><p>This is a limit for your session update signals, where, if you were updating your session in a longer time frame than this value (which is 2 minutes by default), then Countly servers would cap them to this default value. To provide a better session flow logic, as a tandem to the session update signal, the SDK also sends recorded events until that time as a request to the server, and these events are tied to the begin session signal coming before them.</p><p>Session information of a user can be observed from their user profile under the “session history” section with their corresponding events, duration, and starting time:</p><p><img src="https://support.countly.com/hc/article_attachments/9291008662425" alt="003.png"></p><p> </p><p>So the total duration of a session will be calculated by summing up these session duration signals, and these signals would only be sent as long as the user is active or, if not, at least inactive while keeping the app/site open within the inactivity timer’s activity, for automatic session tracking.</p><p>Manual session tracking works on the same principle as the automatic tracking. However, the developer has total control over when and where to send “begin session,” “session update,” and “end session” signals. Also, other inner logic that is ingrained into automatic session tracking must be handled by the developer in order to achieve a proper integration. Which are:</p><ul>
<li data-list-item-id="e0970939770710467d58d3e57d5076934">Sending metrics and location information with the begin session signal.</li>
<li data-list-item-id="e1cffed9b1a674b2a083b68ddb338f9c6">Sending begin session only once per app use/ site visit</li>
<li data-list-item-id="e4ca707fe876a1cec8459f900bb3d71bd">Handling inactivity timer logic (optional, for web SDK)</li>
<li data-list-item-id="efba3f168d0c7072f03a1da7898039b9a">Sending session update signals with time elapsed regularly (with an internal logic).</li>
<li data-list-item-id="ee17c471a9c075e910e3756e85714dac4">Sending end session signal at a proper occasion like tab or app close.</li>
</ul><p>User metrics and location information should also be sent with the begin session signal. Things like an inactivity timer and other time-related matters have to be handled by the developer to record accurate session information, considering the limitations of the platform that they are working with and keeping in mind the behavior and the expectations of the Countly server.</p><p>It should also be kept in mind that, if consents are enabled and “session” consent was not provided, during the initialization,  session tracking will not work.</p><h1 id="h_01HABT18WSV43CFW5YDA5G0BNP">Reporting "Feature Data" Manually with Events</h1><h2 id="h_01HABT18WSXVTMVFRN0SFX427D">Views</h2><p><span data-preserver-spaces="true">Currently, SDK doesn't have any direct mechanism to record views. You may record views by using </span><code><span class="pl-c1" data-preserver-spaces="true">RecordEvent</span></code><span data-preserver-spaces="true"> method. </span></p><p><span data-preserver-spaces="true">There are a couple of other values that can be set when recording a view. </span></p><ul>
<li data-list-item-id="e7eabc448b4569b75970ea8d45d768a2d">
<span data-preserver-spaces="true"><strong>key-</strong></span> <code class="java">[CLY]_view</code> is predefined by SDK, do not change it while recording a view.<br> </li>
<li data-list-item-id="e2391b0d858f2e5e31dfe125cccbe344e">
<span data-preserver-spaces="true"><strong>segmentation- </strong></span><span data-preserver-spaces="true">A map where you can provide the view's name and other information related to views. </span><span data-preserver-spaces="true">You may also provide </span><span data-preserver-spaces="true">custom data for your view to track additional information. It is a mandatory field, you may not set it to </span><span data-preserver-spaces="true"><strong>null</strong></span><span data-preserver-spaces="true">.</span><span data-preserver-spaces="true"></span>
</li>
<li data-list-item-id="e3141a1d3328f6f8182cccb86d7fb7e4c">
<strong>count- </strong>It defines how many times this event occurred. Set it to 1.</li>
</ul><p>Example:</p><pre class="wysiwyg-code-block"><code class="language-java">std::map&lt;std::string, std::string&gt; segmentation;
segmentation["name"] = "view-name";
segmentation["visit"] = "1";
segmentation["segment"] = "Windows";
segmentation["start"] = "1";

Countly::getInstance().RecordEvent("[CLY]_view", segmentation, 1);</code></pre><p><strong>Note: </strong>'name,' 'visit,' 'start', and 'segment' are internal keys to record a view.</p><h1 id="h_01HABT18WTFWFNKVPJJ6G6DEM4">Working with Feedback Widgets</h1><p>Most SDKs provide an easy way to display a widget on the screen. But if you have an elaborate logic which needs you to check and select among multiple widgets that can not be satisfied with the convenience methods SDKs offer manual methods for you to achieve that too.</p><p>You can present any widget you want in 3 steps:</p><ol>
<li data-list-item-id="e64e560753f9dcc28aec6daa93147dc9d">Downloading the list of available widgets from the server</li>
<li data-list-item-id="e1b9706daefa04b9345c6aada4e3657ae">Selecting a widget from that list</li>
<li data-list-item-id="ed6ae5dd16e18c2ab2756664909df3481">Displaying the selected widget</li>
</ol><p>Most of the SDKs provides a method to fetch the widget list from the server and another method for you to present a widget from that list. You can refer to each SDK's respective documentation to check the exact method calls and examples:</p><p>
    <button class="article-unsubscribe" style="padding: 10px 20px;" onclick="window.open('/hc/en-us/articles/34483587332121-Android-24-4#h_01HAVQDM5VNQE1BKTPNSXMX3BM', '_blank')">Android</button><button class="article-unsubscribe" style="padding: 10px 20px;" onclick="window.open('/hc/en-us/articles/34585282246553-iOS-watchOS-tvOS-macOS-24-4#h_01HAVHW0RR6N7WKDSA1GRJXBJ1', '_blank')">iOS</button><button class="article-unsubscribe" style="padding: 10px 20px;" onclick="window.open('/hc/en-us/articles/31734326636572#h_01M74QBNFQ163TKXSDX07GAA4G', '_blank')">Swift</button><button class="article-unsubscribe" style="padding: 10px 20px;" onclick="window.open('/hc/en-us/articles/31592459504537-Web-analytics-23-12-X#h_01HABTQ438NWHSRCMAV4RJJVWX', '_blank')">Web</button><button class="article-unsubscribe" style="padding: 10px 20px;" onclick="window.open('/hc/en-us/articles/31332062133913-React-Native-Bridge-23-12#h_01HAVQNJQS4TRX89X6GSGWQGGV', '_blank')">React Native</button><button class="article-unsubscribe" style="padding: 10px 20px;" onclick="window.open('/hc/en-us/articles/34539364044697-Flutter-24-4#h_01H930GAQ7XASR12CMDC11Q265', '_blank')">Flutter</button><button class="article-unsubscribe" style="padding: 10px 20px;" onclick="window.open('/hc/en-us/articles/28213661170073-Java-23-10#h_01HAVQDM5VNQE1BKTPNSXMX3BM', '_blank')">Java</button>
  </p><h2 id="h_01HABT18WTEHRZTAQ49GRGNBP1">Interpreting Retrieved Feedback Widget Lists</h2><p>When working with feedback widgets, at some point, the available feedback widget list has to be retrieved from the Countly server. The SDK will expose a method for that, and it will be named similar to <code>getAvailableFeedbackWidgets</code>. The return value will be a list of objects that describe the available widgets. The objects will have the following fields, the brackets contain their key in the retrieved JSON:</p><ul>
<li data-list-item-id="eec8c081e1cfc031b1743f5b98f9fef4d">widget id (_id)- This is the respective widget ID that you can also see in your dashboard.</li>
<li data-list-item-id="e2d9863d3d9cc45178b2ebba44780b1a5">widget type (type)- This describes the widget type. It would be either 'nps,' 'survey', or 'rating'.</li>
<li data-list-item-id="e94e8643f6e21d6b51e532eeb6000ebb5">widget name (name)- This is the widget name from your dashboard.</li>
<li data-list-item-id="eb21322ec471109d7260d1c40f3859dc6">widget tags (tg)- This is an Array of String tag values from the widget creation (this would be an empty Array if no tags were assigned).</li>
<li data-list-item-id="ef8529a73a34b01961c944ca6649430c1">appearance information (appearance)- (not exposed in all SDKs) This is some UI information about the widget (currently, only rating and survey widgets would have these values).</li>
</ul><p>In our Web SDK, you would not receive a parsed result. Instead, you would receive the JSON as it would be returned from the server. The returned array would look something like the following:</p><div><pre class="wysiwyg-code-block"><code class="language-json">[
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
]</code></pre></div><h2 id="h_01HABT18WT0D08H8DR2BAD77T2">Reporting a Feedback Widget Manually</h2><p>This guide will go into the reporting of feedback widgets (<a href="https://support.countly.com/hc/en-us/articles/900003407386-NPS-Net-Promoter-Score-" target="_self">nps</a>, <a href="https://support.countly.com/hc/en-us/articles/900004337763-Surveys" target="_self" rel="undefined">surveys</a>, and <a href="https://support.countly.com/hc/en-us/articles/360037641291-Ratings" target="_blank" rel="noopener noreferrer">ratings</a>) manually. It will give more context into how the widget data should be interpreted and how the response should be structured when reporting back to the SDK. Also, it must be noted that not all SDKs contain the functionality to do manual feedback widget reporting. </p><p>The SDK should provide 3 calls to perform this process:</p><ol>
<li data-list-item-id="e0004cb71fde3afafb5122f8ea8de6b47">A call to fetch the widget list from the server.</li>
<li data-list-item-id="ed9e734a2b111a3894c123e65e9e700d5">A call to fetch a single widget's data from the server.</li>
<li data-list-item-id="e3783ca951d0c8b808f01bf294f8ebce9">A call to report a single widget to the server.</li>
</ol><p>The widget list received would be a JSON array of objects corresponding to the widgets. By selecting one of these objects (widgets) and providing it in the second call developer can fetch its data from the server. When receiving the data, it would be packaged in a JSON type object. Their structure would slightly differ depending on the type of widget being reported.</p><p>In case of a survey, widget data would look something like this:<br><br> </p><pre class="c-mrkdwn__pre wysiwyg-code-block" data-stringify-type="pre"><code class="language-json">{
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
}</code></pre><p> </p><p>In case of an NPS widget, the JSON internally would look something like this:</p><pre class="wysiwyg-code-block"><code class="language-json">{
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
}</code></pre><p>And in case of a rating widget, it would look something like this:</p><pre class="wysiwyg-code-block"><code class="language-json">{
 "_id":"62222d125852e20462481193",
 "popup_header_text":"What&amp;#39;s your opinion about this page?",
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
}</code></pre><p>These describe all server-side configured information that would be used to visualize a widget manually. Starting from some style and color-related fields and, finally all questions and their potential answers. In the case of surveys, it also shows the required id's to report survey results.</p><p> </p><p>When reporting these widget's results manually, the filled-out response is reported through the segmentation field of the reporting event. So depending on the type of widget you are reporting, you have to construct a <strong>widgetResult </strong>object, specific to that widget, which would then be utilized in the third call that has been mentioned at the top of this section. In this third call, the developer is expected to provide the widget object obtained from the first call, the widget's data object that has been obtained from the second call, and a properly formed <strong>widgetResult </strong>object that has been created with respect to the type of widget that is being reported. More information on how to form this object is provided below.</p><h3 id="h_01HABT18WVCY6BTEXM9TW7XJ0B">Reporting NPS Widgets Manually</h3><p>To report the results of an NPS widget manually, no information from the widget's data JSON is needed. These widgets can report only two pieces of information - an Integer <strong>rating,</strong> ranging from 0 to 10, and a String <strong>comment</strong>, representing the user's comment.</p><p>Therefore when reporting these results, you need to set two segmentation values, one with the key of "rating" and an Integer value and the other with the "comment" key and a String value.</p><h4 id="h_01HABT18WVKNM54RJC97S4KQ5T">Android Sample Code</h4><p>The following sample code would report the result of an NPS widget:</p><pre class="wysiwyg-code-block"><code class="language-java">Countly.sharedInstance().feedback().getFeedbackWidgetData(chosenWidget, new RetrieveFeedbackWidgetData() {
    @Override public void onFinished(JSONObject retrievedWidgetData, String error) {
        Map&lt;String, Object&gt; segm = new HashMap&lt;&gt;();
        segm.put("rating", 3);//value from 0 to 10
        segm.put("comment", "Filled out comment");

        Countly.sharedInstance().feedback().reportFeedbackWidgetManually(widgetToReport, retrievedWidgetData, segm);
    }
});</code></pre><h4 id="h_01HABT18WV01YQA39M5CJN18WP">Web Sample Code</h4><p>The following code shows what the expected widgetResult objects look like for the NPS widget:</p><pre class="wysiwyg-code-block"><code class="language-javascript">var widgetResult = {
         rating: 3, // between 0 to 10
         comment: "any comment" // string
    };</code></pre><h3 id="h_01HABT18WVQRSQ4RQS28P4QN9R">Reporting Rating Widgets Manually</h3><p>To report the results of a Rating widget manually, again, no information from the obtained widget data is needed. These widgets have similar reporting capabilities to NPS widgets. Similarly there would be an Integer <strong>rating,</strong> ranging from 1 to 5, and a String <strong>comment</strong>, representing the user's comment. Then, in addition to these, there would be an <strong>email</strong> String for the user email and a <strong>contactMe</strong> Boolean (true or false) if the user gave consent to be contacted again or not.</p><h4 id="h_01HABT18WV70HE6GXMF0X9V2AN">Web Sample Code</h4><p>The following code shows what the expected widgetResult objects look like for the Rating widget:</p><pre class="wysiwyg-code-block"><code class="language-javascript">var widgetResult = {
         rating: 3, // between 1 to 5
         comment: "any comment", // string
         email: "email@any.mail", // string
         contactMe: true // boolean
    };</code></pre><h3 id="h_01HABT18WVWCX0W68RGB0FJ1KK">Reporting Survey Widgets Manually</h3><p>To report survey widgets manually, an investigation of the widget data received from the second call is needed. Each question has a question type, and depending on the question type, the answer needs to be reported in a different way. Each question also has it's own ID, which needs to be used as part of the segmentation key when reporting the result.</p><p>The question id can be seen in the "id" field. For example, in the above posted survey JSON the first question has the ID of "1611875792-0". When trying to report the result for a question, <strong>you would append "answ-" to the start of an ID</strong> and then use that as a segmentation key. For example, for the first survey questions, you would have the result segmentation key of "answ-1611875792-0".</p><p>At the end, your widgetResult would look something like this (Web example):</p><pre class="wysiwyg-code-block"><code class="language-javascript">var widgetResult = {
       "answ-1602694029-0": "answer", // for text input fields
       "answ-1602694029-1": 7, // for rating picker
       "answ-1602694029-2": "ch1602694029-0", // there is a question with choices. It is a choice key
       "answ-1602694029-3": "ch1602694030-0,ch1602694030-1" // in case 2 choices selected
      };</code></pre><p>The specific value would depend on the question type. Here is a description of how to report results for different question types:</p><p><strong>Multiple Answer Question</strong></p><p>It has the type "multi". In the question description, there is a field "choices," which describes all valid options and their keys.</p><p>Users can select any combination of all answers.</p><p>You would prepare the segmentation value by concatenating the keys of the chosen options and using a comma as the delimiter.</p><p>For example, the above survey has four options in its first question. If a user chooses the first, third, and fourth options as the result, the resulting value for the answer would be: "ch1611875792-0,ch1611875792-2,ch1611875792-3".</p><p><strong>Radio Buttons</strong></p><p>It has the type "radio". In the question description, there is a field "choices," which describes all valid options and their keys.</p><p>Only one option can be selected.</p><p>You would use the chosen options key value as the value for your result segmentation.</p><p><strong>Dropdown Value Selector</strong></p><p>It has the type "dropdown". In the question description, there is a field "choices," which describes all valid options and their keys.</p><p>Only one option can be selected.</p><p>You would use the chosen options key value as the value for your result segmentation.</p><p><strong>Text Input Field</strong></p><p>It has the type "text".</p><p>You would provide any String you want as the answer.</p><p><strong>Rating Picker</strong></p><p>It has the type "rating"</p><p>You would provide any Integer value from 1 to 10 as the answer.</p><h4 id="h_01HABT18WV5DA061HYZ3FYBCD3">Android Sample Code</h4><p>The following sample code would go through all of the received Survey widgets questions and choose a random answer to every question. It then reports the results:</p><pre class="wysiwyg-code-block"><code class="language-java">Countly.sharedInstance().feedback().getFeedbackWidgetData(chosenWidget, new RetrieveFeedbackWidgetData() {
    @Override public void onFinished(JSONObject retrievedWidgetData, String error) {
        JSONArray questions = retrievedWidgetData.optJSONArray("questions");

        Map&lt;String, Object&gt; segm = new HashMap&lt;&gt;();
        Random rnd = new Random();

        //iterate over all questions and set random answers
        for (int a = 0; a &lt; questions.length(); a++) {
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

                    for (int b = 0; b &lt; choices.length(); b++) {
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
});</code></pre><h1 id="h_01HABT18WV676C95X2768C5PN5">There Is No SDK That I Can Integrate for My Use Case. What Are the Options?</h1><p>Countly SDKs provide you with many options to track your users with the least amount of code in a way that fits your use case. Behind the scene, the SDK would do various tasks to gather information, reshape this information in a way the Countly servers can understand, and prevent the possibility of data loss as much as possible. With the help of the SDKs, you only need to write a single line of code while the SDK does hundreds of lines of work behind the hood. However, the core principles behind these operations are simple even though they are tedious. So if you come across a situation where you can not integrate a Countly SDK into your project, you can still be able to track your users and inform that information to your Countly instance as long as you can send API calls following the core rules and structures that is shared among all Countly SDKs.</p><p>To be able to track your users manually and to share this information you have gathered with your Countly instance you will need to know three things:</p><ol>
<li data-list-item-id="efb72f37006f0e553f191e718670e8485">What information is the server looking for?</li>
<li data-list-item-id="ef00f96f2fbcd6d2ae84635f165546ac1">What API endpoint should you use?</li>
<li data-list-item-id="e0d221ed60cbbeb67c2cfeeb5a53e95db">How should you structure your requests?</li>
</ol><p>As long as you have the answers to these questions, you can track your users and gather information in any way you want as long as you form and send correct requests to your Countly server. Documentations that would be useful to find the answers to these questions are the <a href="https://support.countly.com/hc/en-us/articles/900005345483" target="_blank" rel="noopener noreferrer">Countly glossary</a> to understand the Countly terminology, the <a href="https://api.count.ly/api/core/bulk/ingestion" target="_blank" rel="noopener noreferrer">API documentation</a> to see the endpoints and the data structure, the <a href="https://support.countly.com/hc/en-us/articles/360037753291" target="_blank" rel="noopener noreferrer">SDK Development Guide</a> to see the scope of the endpoints, and the specific documentation of the <a href="https://support.countly.com/hc/en-us/sections/360007310512" target="_blank" rel="noopener noreferrer">SDK</a> of your platform to see the capabilities and the features.</p><h1 id="h_01HABT18WVPPB1PX9J7MG2ZSCT">Handling the Device ID in Your Integrations</h1><p>Countly tracks your users through a parameter called the 'device ID.' This is attached to every request that is sent to the Countly server. This ID consists of String characters.</p><h2 id="h_01HABT18WV7K7Z4RJB5B82AZTY">Interacting With Device ID</h2><h3 id="h_01HABT18WVX6YTM8WK5145BPY1">During Initialization</h3><p>To check SDK initialization logic and for a quick overview regarding device IDs please have a look <a href="https://support.countly.com/hc/en-us/articles/21551709869980-How-SDKs-Work#h_01K01WDBBTDZ1YZ6Q89TQVV6R0" target="_blank" rel="noopener noreferrer">here</a>.</p><p>During initialization, you can:</p><ul>
<li data-list-item-id="eb7a5eab8965d4fc60d6d90bce2571cc0">
<strong>Provide a device ID</strong> - SDK uses your ID instead of generating one</li>
<li data-list-item-id="e32de0546b667f28eca443c6c74db39fa">
<strong>Enable temporary ID mode</strong> - Delay data sending until a real ID is provided</li>
<li data-list-item-id="e5dc8c764d400e3395ba4e14bc4586385">
<strong>Use URL parameters</strong> (Web SDK only) - Inject device ID via URL</li>
<li data-list-item-id="e9b5c0610f4fced93bd8dbbe336936292">
<strong>Clear stored device ID </strong>- To act like first init each time (can inflate user count if you don't provide ID)</li>
</ul><h3 id="h_01GG7QEZ64EJEE01S5NHXGW1QR">After Initialization</h3><h4 id="h_01K5BP513HT1YN0QB9ZA33WJGK">Basic Method</h4><p>Most current SDKs provides a single method called '<strong>setID</strong>' (or its equivalent) for changing device ID after SDK initialization. </p><p>Check <a href="https://support.countly.com/hc/en-us/articles/21655170200220-User-Identification-and-Properties" target="_blank" rel="noopener noreferrer">quick access documentation</a> for checking how you can use this method.</p><p>This method will have this logic:</p><p><img src="https://support.countly.com/hc/article_attachments/22395027226140" width="730" height="900"></p><p>Here merge and non merge indicates:</p><ul>
<li data-list-item-id="e954fd7bb0a9e216a41eae599a8bd04c5">
<strong>Merge</strong>: Meaning you are just changing the ID (alias, nickname in a way) of the <strong>same user</strong>
</li>
<li data-list-item-id="ea58a23cb94bfd1fd978018c9f287f4be">
<strong>Non Merge</strong>: You are creating a <strong>new user</strong>
</li>
</ul><p>SDK detects if current ID is provided by developer or not by its internal device ID type tracking.</p><p>If you are using Consent feature, you should provide consent again after changing device ID.</p><h4 id="h_01K5BP559M6RBKG6RK456Q8V91">Advanced Method</h4><p>If you have a unique scenario where you have to choose when to merge and when to not merge while changing device ID you can use another method called 'changeID' (or its equivalent).</p><p>Check the <a href="https://support.countly.com/hc/en-us/sections/22001374296988-SDK-Specs" target="_blank" rel="noopener noreferrer">SDK Spec documentation</a> of the SDK you are using for <strong>Extended Device ID Management </strong>article to learn how you can use this method.</p><p>Most Countly SDKs provide calls to see the current device ID and the device ID type. The main types you would like to check for device ID management are to see if the ID was SDK-generated or developer-supplied.</p><ol>
<li data-list-item-id="edda818d464de098f5584cfb3eb9795d7">
<strong>Change device ID </strong><em><strong>without</strong></em><strong> merging</strong>. That will end the session of the current user, sync all the left data and, when the SDK tracks sessions automatically, start a new session for the new user (device ID). If you call the session methods yourself, start the new user's session yourself (Web SDK 26.8.0+: call <code>begin_session</code> after the change). Basically creating a new user.</li>
<li data-list-item-id="e7db2430aed1778042748089ccddce62e">
<strong>Change device ID </strong><em><strong>with</strong></em><strong> merging.</strong> This will change the old device ID into new device ID, and start a new session. This will basically changing the ID of the old user. If this new ID was already being used before, then in server data under the old device ID will be merged into the new ID you provide.</li>
</ol><div class="callout callout--warning"><p>Merging is useful when you want to migrate from SDK generated IDs to your own user identifier. However it is a costly operation in server so it should not be spammed.</p></div><h3 id="h_01GG7QKAWDG3P7QC5G691MS9R8">Offline / Temporary ID Mode</h3><p>If this mode is enabled, no data will be sent to the server until a new device ID value is provided while still tracking user data.</p><p>After new ID is provided, all stored data so far will be sent to the server and assigned to this user (device ID).</p><h2 id="h_01K5BRKF6HABPDV21DNHYB2608">Implementing Strategies</h2><p>A quick guide to implementing the strategies mentioned at Strategy Guide.</p><p id="h_01JX9TG0FJ8R9ZVFNCD1RQMZPJ"><strong>Strategy 1: Device-Based Tracking (Default)</strong></p><p>This is how SDK tracks normally. You do not need to change anything.</p><p id="h_01JX9TG0FJK4KKP1EJBYN6Q5FG"><strong>Strategy 2: Known User Tracking (after Auth tracking)</strong></p><p>This strategy is only for tracking after a user authenticates:</p><ul>
<li data-list-item-id="eae8f0691fc63b017c50f140310db8a5c">Clear stored IDs with init config option</li>
<li data-list-item-id="ef978b34a73f74dd1124097b6cc33dda3">Provide device ID during SDK init in config</li>
<li data-list-item-id="ee39de9b8b13cc389322e12b4f6fad6ce">Make sure you are initializing only after user information is available</li>
</ul><p id="h_01JX9TG0FKQ1FHP8FFW1RKRTN2"><strong>Strategy 3: Known User Tracking (pre and after Auth tracking)</strong></p><p>This strategy starts tracking directly when an application or website open, even before authentication however it refrains from sending this data until user authenticates:</p><ul>
<li data-list-item-id="ed89c38e90ed30d18a5437826509ee8d5">Start with temporary ID mode with init config option</li>
<li data-list-item-id="e85742bce6f6e048ae7f031a86711c344">When user authenticates change device ID with 'setID' method</li>
<li data-list-item-id="e65b75ece9ceeccf3a755d0ea497f50eb">When user logs out enter temporary ID mode again</li>
</ul><p id="h_01JX9TG0FK0ZF5BF1D4SNGZ882"><strong>Strategy 4:</strong> <strong>Anonymous and Known User Tracking</strong></p><p>With this strategy you will start tracking the user directly without waiting for authentication to send data:</p><ul>
<li data-list-item-id="e7a30cb689003bbaf50adf5ece07506ec">Clear stored IDs with init config option</li>
<li data-list-item-id="efe0fcc7edd324ccd2cd73f68db8d706f">When user authenticates change the device ID with 'setID' method</li>
</ul><h1 id="h_01HABT18WWYQ2QYPZY3GHZBA9B">Setting Custom User Metrics</h1><p>User metrics are sent when starting a session or requesting remote config. Some SDKs expose functionality to override the SDK set metric values or provide custom ones.</p><p>Not all keys are used by all SDKs. Here is a list of metric keys used by Countly:</p><ul>
<li data-list-item-id="e2270de49ed38150e2f203cfe54994d59">
<strong>_os</strong>- The name of the platform/operating system.</li>
<li data-list-item-id="e4c29436a19bbda3b391c04f6f0b5a7d6">
<strong>_os_version</strong>- Version of platform/operating system.</li>
<li data-list-item-id="ec68644cb30fa0cdb8952f534207801c8">
<strong>_app_version</strong>- sets the application version. For some platforms, this is retrieved from the app configuration.</li>
<li data-list-item-id="e93bb1aace0685b05ae583b49ddc33d4c">
<strong>_device</strong>- Device model name.</li>
<li data-list-item-id="ed0a11655c9344695fe9873947e376cdc">
<strong>_device_type</strong>- sets what kind of device is using the app. The potential values are: "console," "mobile," "tablet," "smart tv," "wearable," "embedded," "desktop".</li>
<li data-list-item-id="efaa41893219d1e114bf352730c7cc53d">
<strong>_resolution</strong>- The screen resolution of the device.</li>
<li data-list-item-id="eac1087d48adf35a2849098fef2ef978e">
<strong>_density</strong>- Screen density of the device.</li>
<li data-list-item-id="e6060536a70055924105748097101aa2f">
<strong>_locale</strong>- Locale or language of the device in ISO format.</li>
<li data-list-item-id="e5129487db567a93d92fb9a59ea8f859f">
<strong>_store</strong>- (Mobile SDK) A source where the user came from.</li>
<li data-list-item-id="e77300cb3cd7fb7ecaac21dcbe7b579aa">
<strong>_carrier</strong>- (Mobile SDK) Carrier or operator used for connection.</li>
<li data-list-item-id="ec895abf7d75675dd8b2ce7b7cd5dda11">
<strong>_has_watch</strong>- (iOS SDK).</li>
<li data-list-item-id="e9a0c0b45316cdab6899da16da1c6a57b"><div><div>
<strong>_installed_watch_app</strong>- (iOS SDK). </div></div></li>
<li data-list-item-id="e249e8700b756bfd2bd5e28a1e937d3ca">
<strong>_browser</strong>- (Web SDK) Browser name.</li>
<li data-list-item-id="e96441a4bb3c3ded1cc09cdef32e3dc8d">
<strong>_browser_version</strong>- (Web SDK) Browser version.</li>
<li data-list-item-id="ee74ba5726fb751b2d2d4e36ae3e9f933">
<strong>_ua</strong>- (Web SDK) User agent String.</li>
</ul><h1 id="h_01HABT18WWS0TZ37FZX1FW3ECS">Preparing Your App for Symbolication</h1><p>This section will guide you through the Android, iOS, and JavaScript symbolication processes.</p><h2 id="h_01HABT18WWB8BGBKK00RD3PA1W">Android</h2><p>Android's official tool for code shrinking and obfuscation is called ProGuard. A detailed description of its usage can be found <a href="https://developer.android.com/studio/build/shrink-code.html" target="_blank" rel="noopener noreferrer">here</a>. There is also a paid tool with additional features called <a href="https://www.guardsquare.com/en/dexguard" target="_blank" rel="noopener noreferrer">DexGuard</a>. Both ProGuard and DexGuard can be used for Countly crash symbolication. Currently, we do not support any other Android obfuscation libraries.</p><p>If you are using Android Studio for development, the mapping files will not be produced when you make instant runs. For them to appear, you will either need to generate a signed APK or choose the <strong>Build APK</strong> option.</p><div class="wysiwyg-text-align-center img-container"><img src="https://archive.count.ly/images/guide/e31d5d2-3.png"></div><p>After the build is complete, the symbol file called <code>mapping.txt</code> can be found under <code>&lt;module-name&gt;/build/outputs/mapping/release/</code> or <code>&lt;module-name&gt;/build/outputs/mapping/debug/</code>, depending on how you initiate the build process.</p><h3 id="h_01HABT18WW4ZW13QKAAV1GZSBB">ProGuard Rules</h3><p>You can add some rules to ProGuard (or DexGuard) and modify how it runs. These rules should be added to the <strong>proguard-rules.pro</strong> file. You may find more information in the ProGuard <a href="https://www.guardsquare.com/manual/configuration/usage" target="_blank" rel="noopener noreferrer">manual</a>.</p><p>For the best symbolication results, you should include this line in your ProGuard rule file:</p><pre class="wysiwyg-code-block"><code class="language-plaintext">-keepattributes SourceFile,LineNumberTable</code></pre><p>To include also the source file name in the symbolication results, we recommend not to have the following line in your proguard file:</p><pre class="wysiwyg-code-block"><code class="language-plaintext">-renamesourcefileattribute SourceFile</code></pre><h2 id="h_01HABT18WWQ6R5BYSGCNXTKTGY">iOS</h2><p><span style="color: #000000;">The symbol file is a dSYM file for iOS.</span></p><ul>
<li data-list-item-id="e4903c51884767dbb9fa92616f87296d3">A dSYM file is Apple's standard Mach-O file which contains debug symbols for a given build.</li>
<li data-list-item-id="e4e5066a0648f34d5d96a757e31973416">It includes debug symbols for all architectures used for the build (e.g. armv7, arm64).</li>
<li data-list-item-id="e68bd51a8184b59d12d59940e4ee55263">Its size may vary depending on the original source code and libraries used in the project.</li>
<li data-list-item-id="ecdf932a9e6f3852818e386f7f66a8683">It is a file-like folder structure, and actual dSYM data is in the binary file <code>AppName.app.dSYM/Contents/Resources/DWARF/AppName</code>.</li>
</ul><h3 id="h_01HABT18WW3S1CDQA8S8D7XWB1">dSYM Location</h3><p>First of all, for each executable target (main app, extensions, and Cocoa Touch Frameworks) in the project, a separate dSYM file is generated when the project is built. The dSYM location depends on the build settings. By default, it is defined by <code>$DWARF_DSYM_FOLDER_PATH</code> Xcode Environment Variable.</p><p>An example location is: <code>~/Library/Developer/Xcode/DerivedData/AppName-abcdef0123456789/Build/Products/Release-iphoneos/AppName.app.dSYM</code></p><p>In addition, if you use the <code>Product &gt; Archive</code> option in Xcode to create the <code>.xcarchive</code> of your app, you may find a dSYM already created inside the <code>.xcarchive</code>. By default, its location is: <code>~/Library/Developer/Xcode/Archives/YYYY-MM-DD/AppName DD-MM-YYYY, HH.mm.xcarchive/dSYMs</code></p><h3 id="h_01HABT18WWB2RYD1XCT9HESD1D">Automatic dSYM Upload</h3><p>For automatic dSYM, please see the Countly iOS SDK documentation <a href="https://support.countly.com/hc/en-us/articles/360037753511#h_01HAVHW0RN851W5J4BQX3FN938" target="_self" rel="undefined">here</a>.</p><h2 id="h_01HABT18WWMW9E0W66Z9QMN1P7">JavaScript</h2><p>In order to symbolicate errors, we need a source map file. We will try to lay out how you can produce a source map file for builds that use Webpack, you can also consult your build tool's documentation on how to generate one for your builds.</p><p>So, for this demonstration, we will use the <a href="https://github.com/Countly/countly-sdk-web/tree/master/examples/Symbolication" target="_self">sample frontend application</a> that is available in the Countly Web SDK repository. It is a simple project with just one source file <code>src/index.js</code> that imports a third-party dependency, the Countly SDK, and binds a couple of buttons to throw errors.</p><pre class="wysiwyg-code-block"><code class="language-javascript">import Countly from "countly-sdk-web"

Countly.init({
  app_key: "YOUR_APP_KEY",
  app_version: "1.0",
  url: "https://try.count.ly",
  debug: true
});

//track sessions automatically
Countly.track_sessions();

//track pageviews automatically
Countly.track_pageview();

//track any clicks to webpages automatically
Countly.track_clicks();

//track link clicks automatically
Countly.track_links();

//track form submissions automatically
Countly.track_forms();

//track javascript errors
Countly.track_errors();

//let's cause some errors
function cause_error(){
  undefined_function();
}

window.onload = function() {
  document.getElementById("handled_error").onclick = function handled_error(){
    Countly.add_log('Pressed handled button'); 
    try {
      cause_error();
    } catch(err){
      Countly.log_error(err)
    }
  };

  document.getElementById("unhandled_error").onclick = function unhandled_error(){
    Countly.add_log('Pressed unhandled button'); 
    cause_error();
  };
}</code></pre><p>We also have a webpack configuration that takes this source file, resolves its import, and minifies the resulting file, creating a single minified file <strong>dist/main.js</strong>. Also, note that we've set the <a href="https://webpack.js.org/configuration/devtool/" target="_self">devtool</a> option to <code>hidden-source-map</code> which means webpack will generate a source map file but will not reference it in the <strong>main.js</strong> file. This is typically ideal for production environments where you don't need to inspect the underlying code in the browser. You might want to go with <code>source-map</code> in development environments, it <em>will</em> reference the source map file in <strong>main.js</strong> and ease debugging in the browser.<br> </p><pre class="wysiwyg-code-block"><code class="language-javascript">const path = require('path');
const webpack = require('webpack');
const TerserPlugin = require('terser-webpack-plugin');

module.exports = {
  mode: 'development',
  plugins: [new webpack.ProgressPlugin()],
  devtool: "hidden-source-map",

  module: {
    rules: [{
      test: /\.(js|jsx)$/,
      include: [path.resolve(__dirname, 'src')],
      loader: 'babel-loader'
    }]
  },

  optimization: {
    minimize: true,
    minimizer: [new TerserPlugin()],
  },

  output: {
    devtoolModuleFilenameTemplate: '[resource-path]',
    devtoolFallbackModuleFilenameTemplate: '[absolute-resource-path]'
  }
};
</code></pre><p>Here is a screenshot of how you would run the webpack with npx and use the webpack package that would be installed along with your project.</p><p><img src="https://support.countly.com/hc/article_attachments/21315980675481" alt="1612759824.png"></p><p>Then, you can see that webpack produced<strong> themain.js</strong> file along with its source map file <strong>main.js.map</strong>. Now, we just need to upload that source map file to our Countly instance.</p><p><img src="https://support.countly.com/hc/article_attachments/21316000824473" alt="1612759876.png"></p><h1 id="h_01HDNHXZ2Y30VG0D1TKCYPHJXT">Acquiring Public Key or Certificate for SSL Pinning</h1><p>You can use the "<a href="https://www.openssl.org/source/">openssl</a>" command line utility to get this information.</p><h2 id="h_01HEHTTDPAS4D3X2T8SWKVHMR8">Acquiring the SSL Public Key from a Server</h2><p>To get the current public key from your server you can use the following snippet (replace xxx.server.ly with your server name):</p><pre class="wysiwyg-code-block"><code class="language-bash" lang="bash">#get the public key
openssl s_client -connect xxx.server.ly:443 | openssl x509 -pubkey -noout
</code></pre><p>That command would produce output similar to the following:</p><pre class="wysiwyg-code-block"><code class="language-bash" lang="bash">depth=2 C = CC, O = XXX Server Service, CN = X1 Z1
verify return:1
depth=1 C = CC, O = XXX Server Service, CN = Y2 Z34
verify return:1
depth=0 CN = *.xxx.server.ly
verify return:1
-----BEGIN PUBLIC KEY-----
MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAqBv1G1nbGTlZa5ARZYSy
x+ZfVZLaWJlHrIm8crPjj6X/LXfPj/K/bBeVwB2VrpEfLr/vJsv4AC3Dp+YZzchv
zOQUBIiJW0xZ3DXaV9arok9vUk1Srdphr6AO8gixS8Hv7Jnd6B+GszZxtE1tTxjg
5mzm67V1gg0dKSEKEvX49YdVsjj6HKSzqK8J1GS/gllgUuACZMMtxi3L9eBtOkZZ
ihgtHLuL5kf6i5sKb0nZUvCh5cxInNnDE3NohzHacC0p8Uah4WvnJ6nNLFD76xYG
fEn98nqOp9Lw+T4UWuH9A5D+uR4L/6rcHvNvqGlgKX0uZkKuyZnhVdjXeunQzwmX
UwIDAQAB
-----END PUBLIC KEY-----
</code></pre><p>The public key for <code>xxx.server.ly</code> is returned in the pem format, its bytes are between the <code>-----BEGIN PUBLIC KEY-----</code> and<code>-----END PUBLIC KEY-----</code> tags. You would not copy the tags and just the characters between them when providing this information to the SDK. Remember to not add any newlines when providing this to the SDK.</p><h2 id="h_01JS24D9C7038QHC5GNGFYE8P3">Acquiring the SSL Certificate Information from a Server</h2><p>To get the whole certificate from your server you can use the following snippets (replace xxx.server.ly with your server name):</p><pre class="wysiwyg-code-block"><code class="language-bash" lang="bash">#get the list of certificates
openssl s_client -connect xxx.server.ly:443 -showcerts
</code></pre><p>The command would produce output similar to the following (for improving readability, the certificate related bytes are cut short):</p><pre class="wysiwyg-code-block"><code class="language-bash" lang="bash">CONNECTED(00000003)
depth=2 O = Digital Signature Trust Co., CN = DST Root CA X3
verify return:1
depth=1 C = US, O = Let's Encrypt, CN = Let's Encrypt Authority X3
verify return:1
depth=0 CN = xxx.server.ly
verify return:1
---
Certificate chain
 0 s:/CN=xxx.server.ly
   i:/C=US/O=Let's Encrypt/CN=Let's Encrypt Authority X3
-----BEGIN CERTIFICATE-----
MIIEKDCCAxCgAwIBAgISA+z3u2fRWjX3pN/gVx3hU69zMA0GCSqGSIb3DQEBCwUA
MEoxCzAJBgNVBAYTAlVTMRYwFAYDVQQKEw1MZXQncyBFbm...
-----END CERTIFICATE-----
 1 s:/C=US/O=Let's Encrypt/CN=Let's Encrypt Authority X3
   i:/O=Digital Signature Trust Co./CN=DST Root CA X3
-----BEGIN CERTIFICATE-----
MIIDdzCCAl+gAwIBAgIQAqxcJmoA5OoRVjRk4VSSbzAN...
-----END CERTIFICATE-----
---
Server certificate
subject=/CN=xxx.server.ly
issuer=/C=US/O=Let's Encrypt/CN=Let's Encrypt Authority X3
---
No client certificate CA names sent
Peer signing digest: SHA256
Server Temp Key: ECDH, P-256, 256 bits
---
SSL handshake has read 3072 bytes and written 460 bytes
---
New, TLSv1/SSLv3, Cipher is ECDHE-RSA-AES256-GCM-SHA384
Server public key is 2048 bit
Secure Renegotiation IS supported
Compression: NONE
Expansion: NONE
No ALPN negotiated
SSL-Session:
    Protocol  : TLSv1.2
    Cipher    : ECDHE-RSA-AES256-GCM-SHA384
    Session-ID: B049D3E8126B5421704F7F793EBF78E2B595A7B4820341F169F5C394D177697A4
    Session-ID-ctx:
    Master-Key: 05F08C1C9B9E5EDC01A3A51DA3B656E715E1173186C3167EDC758BFBB7603A80
    PSK identity: None
    PSK identity hint: None
    SRP username: None
    Start Time: 1642277969
    Timeout   : 7200 (sec)
    Verify return code: 0 (ok)
---
</code></pre><p>The produced output would contain information about multiple certificates, it shows the certificate chain of trust to the respective root certificate authority. The specific certificate information for your server would be at the top and that is the one you would need to copy.</p><p>You would copy the string/bytes between the first <code lang="bash">---BEGIN CERTIFICATE---</code> and <code lang="bash">-----END CERTIFICATE-----</code> tags and paste them to init block of the SDK that you are using. Remember to not add any newlines when providing this to the SDK.</p><h1 id="h_01HDNJK8PAE5GEQWRFDS4KD6S6">Common SSL Certificate Problems</h1><p>Problems might be encountered related to SSL or certificate exceptions. <a href="https://developer.android.com/privacy-and-security/security-ssl">Here</a> is a list of common reasons for issues in Android.</p><p>Sometimes a good way of exploring the cause of the problem is the same openssl certificate command:</p><pre class="wysiwyg-code-block"><code class="language-bash" lang="bash">openssl s_client -connect xxx.server.ly:443 -showcerts</code></pre><p>Example output might look like this:</p><pre class="wysiwyg-code-block"><code class="language-bash" lang="bash">0056931101000000:error:10080002:BIO routines:BIO_lookup_ex:system lib:crypto/bio/bio_addr.c:738:nodename nor servname provided, or not known
connect:errno=0</code></pre><p>Its error codes may lead to a solution.</p><p>A common issue, which can be encountered is that the server's certificate does not contain the full chain of trust in it and it shows only 1 entry. In such cases, <a href="https://serverfault.com/questions/875297/verify-return-code-21-unable-to-verify-the-first-certificate-lets-encrypt-apa" target="_blank" rel="noopener noreferrer">this</a> may be helpful.</p><h1 id="h_01HDZY2VYR54AX1CZKP46A98EJ">Tracking Events in a WebView</h1><p>Incase you are using a WebView in your application, you can establish communication between the WebView and the native application. This will allow you to send data from the WebView to the native application and vice versa.</p><p>This can be used to track information that happens inside the WebView and send it to the native application. For example, if you have a WebView that is used to display a web page, you can track the page views inside the WebView and send them to the native application. The native application can then send this information to Countly.</p><h2 id="h_01HE01VEM5PTGQFQBKG1WHE8KP">Tracking from Host or Child</h2><p>There are two scenarios which can shape the nature of this communication:</p><p>The first is when you want to track everything from the SDK running in the native application. In this case, the WebView would be sending information(events) to the native application and the native application would be using this information to send events.</p><p>The second scenario is when you want to track events happening inside the WebView from an SDK running inside the web app on that view. In this case, the native application would send the current device ID to the WebView and the WebView would use this device ID to send events directly to the server. In this scenario if session tracking is desired it should only be done in the native application.</p><p>Here we will demonstrate two methods to establish communication between the WebView and the native application. Each for different platforms and scenarios mentioned above.</p><h2 id="h_01HE01VEM5HHNMVD0P9VNHMNZD">Tracking Depending on the Native Platform</h2><h3 id="h_01HDZY2VYRXV4301CSARPRFPZP">Android</h3><h4 id="h_01HEA8VVYTFHXHE7K8VZ6CTVWT">Tracking Events from the WebView</h4><p>To track events happening inside the web app, that the user is interacting with through the WebView, with the SDK running on that web app (it is assumed to be Web SDK here) you would need to send device ID of the user to that SDK from the native app and you would need to modify the init configuration of the SDK running on that web app. </p><p>Assuming you have already created a WebView in your native application, next you would need to enable the JavaScript and local storage access on that WebView:</p><div><pre class="wysiwyg-code-block"><code class="language-java">// for example
private WebView webView;
webView = findViewById(R.id.webview);
WebSettings webSettings = webView.getSettings();
webSettings.setJavaScriptEnabled(true); // Enable JS
webSettings.setDomStorageEnabled(true); // Enable local storage access
webView.setWebViewClient(new WebViewClient());</code></pre></div><p>Then you would need to load the URL of the web app by adding device ID to the search query:</p><div><pre class="wysiwyg-code-block"><code class="language-java">String deviceID = Countly.sharedInstance().deviceId().getID(); // get device ID
webView.loadUrl("https://your.web.app.address?cly_device_id=" + deviceID);</code></pre></div><p>This way when the SDK is initialized inside the WebView it would use the device ID you provided. During the initialization of the SDK of your web app you would need to set 'clear_stored_id' to true or set the 'storage' to 'none':</p><div><pre class="wysiwyg-code-block"><code class="language-javascript">Countly.init({
   app_key: "YOUR_APP_KEY",
   url: "https://xxx.count.ly",
   clear_stored_id: true,
   // OR you can use:
   // storage: "none"
});</code></pre></div><p id="h_01HEA9PTY20MT5R1TE5XF0YVD2">From this point on all events you send with the web SDK on that web app would be registered for the same user that was using the native app. A key point here is to not track sessions with the Web SDK if you are already tracking it at the native app.</p><h4 id="h_01HE01VEM5C8W6S7JDQ0EP2SB1">Tracking Events from the Native App</h4><p>There are three things that need to be done to establish communication between the WebView and the native application on Android:</p><ul>
<li data-list-item-id="e6f903073faa8e9962d95796cafdebb76">To enable JavaScript in the WebView</li>
<li data-list-item-id="e5e3d88881f3ceb71e9b41b1f93170e2b">Add a JavaScript Interface that expects a message (and sends an event with it)</li>
<li data-list-item-id="ef11bd10c162761b9a6fb3016ced1d6ce">Use the method that sends a message to native side at the web app</li>
</ul><p>Here is an example of how to send events from WebView to the native application assuming you have set a WebView:</p><pre class="wysiwyg-code-block"><code class="language-java">// for example you have set up a WebView like this
private WebView webView;
webView = findViewById(R.id.webview);
WebSettings webSettings = webView.getSettings();
webSettings.setJavaScriptEnabled(true); // Enable JS here
webSettings.setDomStorageEnabled(true);
webView.addJavascriptInterface(new JSBridge(), "JSBridge"); // Add JS Interface
webView.setWebViewClient(new WebViewClient());</code></pre><p>We will need a class where we define the method we will use to send a message from web app:</p><div><pre class="wysiwyg-code-block"><code class="language-java">// Define the class we will add with JS Interface
class JSBridge {
    @JavascriptInterface
    public void communicate(String key) { // method that will get message 
        Countly.sharedInstance().events().recordEvent(key); // record an event with message
    }
}</code></pre></div><p>Then on the WebView side, you can send messages to the native application using the method we created in our class at native side. Here is an example of how to do this:</p><pre class="wysiwyg-code-block"><code class="language-javascript">// create a function that uses the JSBridge we have declared at native side
function sendMessage(message) {
  JSBridge.communicate(message);
}</code></pre><p>Calling this method with a message you provide would result in that message to be used as a key of an event and recorded at the native side by the SDK running there.</p><h3 id="h_01HE01VEM6H1VRDJNDHJ0A2Z1K">iOS</h3><h4 id="01HEAAX5QBHWXE0ES9Y9NMH4GZ">Tracking Events from the WebView</h4><p>To track events inside the WebView the only thing you need to do at the native side is to pass the device ID of the user:</p><pre class="wysiwyg-code-block"><code class="language-objectivec">// Lets assume you have a WebView like this
import UIKit
import WebKit
class ViewController: UIViewController, WKUIDelegate, WKScriptMessageHandler {
  var webView: WKWebView!

  override func loadView() {
    let webConfiguration = WKWebViewConfiguration()
    webView = WKWebView(frame: .zero, configuration: webConfiguration)
    webView.configuration.preferences.javaScriptEnabled = true
    webView.uiDelegate = self
    view = webView
  }
  override func viewDidLoad() {
    super.viewDidLoad()
    
    // get device ID
    let id = Countly.sharedInstance().deviceID()
    
    // your web app url + device ID
    let myURL = URL(string:"https://your.app.url?cly_devide_id=" + id)
    let myRequest = URLRequest(url: myURL!)
    webView.load(myRequest)
  }
}</code></pre><p>At your web app initialize the SDK like this:</p><pre class="wysiwyg-code-block"><code class="language-javascript">// Making sure that SDK does not try to use the device ID from storage
Countly.init({
   app_key: "YOUR_APP_KEY",
   url: "https://xxx.count.ly",
   clear_stored_id: true,
   // OR you can use:
   // storage: "none"
});
</code></pre><p>Now you can use the SDK inside the web app as normal and all events would be registered under the user from the native app. Session tracking should not be enabled inside the web app if it was enabled at the native side.</p><h4 id="01HEAAXF77XNR21YXRT9FF2FZ6">Tracking Events from the Native App</h4><p>To track events from your native app you can use a simple userContentController and pass a message from the WebView which then you can use for sending events or more:</p><pre class="wysiwyg-code-block"><code class="language-objectivec">// Lets assume you have a WebView like this
import UIKit
import WebKit
class ViewController: UIViewController, WKUIDelegate, WKScriptMessageHandler {
  
  // Controller logic here
  func userContentController(_ userContentController: WKUserContentController, didReceive message: WKScriptMessage) {
    // You can create an event with message from JS side here
    print(message.body)
    Countly.sharedInstance().recordEvent(message.body)
  }

  var webView: WKWebView!
  var webHandler: String = "jsHandler" // handler name. We will use this at WebView

  override func loadView() {
    let webConfiguration = WKWebViewConfiguration()
    webView = WKWebView(frame: .zero, configuration: webConfiguration)
    webView.configuration.preferences.javaScriptEnabled = true
    
    // Assign controller here
    let contentController = WKUserContentController()
    webView.configuration.userContentController = contentController
    webView.configuration.userContentController.add(self, name: webHandler)
  
    webView.uiDelegate = self
    view = webView
  }
  override func viewDidLoad() {
    super.viewDidLoad()
    let myURL = URL(string:"https://your.app.url") // your web app url
    let myRequest = URLRequest(url: myURL!)
    webView.load(myRequest)
  }
}</code></pre><p>At your web app create a function like this:</p><pre class="wysiwyg-code-block"><code class="language-javascript">// You can call this function inside your web app to send a message to your native app
function sendMessage(param) {
  try {
    window.webkit.messageHandlers.jsHandler.postMessage(param); // we send message here
  } catch (error) {
    // log or sth else
  }
}
</code></pre><h1 id="h_01HEADFCRX3BVR8QZNKQZY3B0T">Using Web SDK Inside a Flutter Web App</h1><p>One of the ways to execute JavaScript in Dart is to use Dart:js library (another way would be to use its superset, the 'js' library). Using this library you can use the Countly methods inside your Dart code. However it depends on you defining the functions you will use before hand. So an example strategy to use Web SDK inside a Flutter Web App would go through these steps:</p><ul>
<li data-list-item-id="e63d73d2010c0f0a0e8eb26241c4ee9f5">Add a new '.js' file in 'web' folder of your project</li>
<li data-list-item-id="ed259d71b898216f6ee8b4df50a3725d3">Inside that file set some methods to call later:</li>
</ul><div><pre class="wysiwyg-code-block"><code class="language-javascript">// lets say inside the my_methods.js file you have created
function sendEvent(key) {
    Countly.add_event({key: key});
}</code></pre></div><ul><li data-list-item-id="e061310f93f43bffad71cbff78b50ce82">At the 'head' tag of index.html add this file and Countly script as a source:</li></ul><pre class="wysiwyg-code-block"><code class="language-auto language-html">&lt;script type='text/javascript' src='https://cdn.jsdelivr.net/npm/countly-sdk-web@latest/lib/countly.min.js' defer&gt;&lt;/script&gt;
&lt;script src="my_methods.js" defer&gt;&lt;/script&gt;
&lt;body&gt;
&lt;script&gt;
// ... Flutter related code here

// initialize Countly
Countly.init({
   app_key: "YOUR_APP_KEY",
   url: "https://xxx.count.ly"
});
&lt;/script&gt;
&lt;/body&gt;</code></pre><ul>
<li data-list-item-id="ea15315341573c7eafd3024fe07dbca2f">Now in flutter import dart:js</li>
<li data-list-item-id="e87c6be3aa902f57ddcb1317bbcb530f5">And use js.context.callMethod('method_name',['args']) to call those methods:</li>
</ul><pre class="wysiwyg-code-block"><code class="language-java">import 'dart:js' as js; // import the library

// ... your other code here

// lets say you have a button that triggers this function:
void webEvent() {
   js.context.callMethod('sendEvent',['some_key']); // call the method from my_methods.js
}</code></pre><p>Now you should be able to send an event with a key you want in your code. You can change things according to your own project inspiring from these basic principles.</p><h1 id="h_01HJ5MD0WB97PA9Z04NG2G0AKC">What Information Is Collected by the SDKs</h1><p>The following description mentions data that is collected by SDK's to perform their functions and implement the required features. Before any of it is sent to the server, it is stored locally.</p><div class="callout callout--info"><p>Where the data is stored depends on the SDK. The Swift SDK, for example, keeps the requests waiting to be sent in an SQLite database, <code>CountlyRequests.sqlite</code>, written one transaction at a time, and its other values in <code>UserDefaults</code>. See its <a href="https://support.countly.com/hc/en-us/articles/31734326636572#h_01M74QBNDDZ747S7CGT39Z9YGJ" target="_blank" rel="noopener noreferrer">SDK Data Storage</a> section.</p></div><h2 id="h_01HJ5NDP00ATX2WXQAN1MJCCS1">Parameters Sent With Every Request</h2><p>When sending any network requests to the server, the following informations are sent in addition of the main data.</p><figure class="wysiwyg-table wysiwyg-table-align-left"><table class="table--bordered table--color-header">
<thead><tr style="height: 22px;">
<th style="height: 22px; text-align: left; vertical-align: middle; width: 25%;" scope="colGroup">Parameter Name</th>
<th style="height: 22px; text-align: left; vertical-align: middle; width: 75%;" scope="colGroup">Description</th>
</tr></thead>
<tbody>
<tr style="height: 22px;">
<td style="height: 22px; text-align: left; vertical-align: middle; width: 25%;">timestamp</td>
<td style="height: 22px; text-align: left; vertical-align: middle; width: 75%;">timestamp that request is created at</td>
</tr>
<tr style="height: 22px;">
<td style="height: 22px; text-align: left; vertical-align: middle; width: 25%;">hour</td>
<td style="height: 22px; text-align: left; vertical-align: middle; width: 25%;">hour that request is created at</td>
</tr>
<tr style="height: 22px;">
<td style="height: 22px; text-align: left; vertical-align: middle; width: 25%;">tz</td>
<td style="height: 22px; text-align: left; vertical-align: middle; width: 75%;">timezone of the request that is created on</td>
</tr>
<tr style="height: 22px;">
<td style="height: 22px; text-align: left; vertical-align: middle; width: 25%;">dow</td>
<td style="height: 22px; text-align: left; vertical-align: middle; width: 75%;">day of the week that request is created at (For Countly, the week commences on Sunday, designated as index 0)</td>
</tr>
<tr style="height: 22px;">
<td style="height: 22px; text-align: left; vertical-align: middle; width: 25%;">sdk_version</td>
<td style="height: 22px; text-align: left; vertical-align: middle; width: 75%;">version of the SDK that request is created from</td>
</tr>
<tr style="height: 22px;">
<td style="height: 22px; text-align: left; vertical-align: middle; width: 25%;">sdk_name</td>
<td style="height: 22px; text-align: left; vertical-align: middle; width: 75%;">name of the SDK that request is created from</td>
</tr>
<tr style="height: 22px;">
<td style="height: 22px; text-align: left; vertical-align: middle; width: 25%;">app_key</td>
<td style="height: 22px; text-align: left; vertical-align: middle; width: 75%;">key for the app that is sending the request</td>
</tr>
<tr style="height: 22px;">
<td style="height: 22px; text-align: left; vertical-align: middle; width: 25%;">device_id</td>
<td style="height: 22px; text-align: left; vertical-align: middle; width: 75%;">unique device identifier that request is created for</td>
</tr>
<tr style="height: 22px;">
<td style="height: 22px; text-align: left; vertical-align: middle; width: 25%;">av</td>
<td style="height: 22px; text-align: left; vertical-align: middle; width: 75%;">application version if it is provided</td>
</tr>
</tbody>
</table></figure><p> </p><p>Here is an example of a base request. To visualize things better it is URL decoded. When sending, data has to be URL encoded</p><pre class="wysiwyg-code-block"><code class="language-plaintext">https://xxx.server.ly/i?timestamp=1703164988058&amp;hour=14&amp;tz=180&amp;dow=4&amp;sdk_version=23.12.0&amp;sdk_name=CountlySDK&amp;app_key=APP_KEY&amp;device_id=DEVICE_ID&amp;av=1.0.0&amp;rr=0</code></pre><h2 id="01HJ678RSDEGG93FK2RS9RS0GW">Parameters Specific to Certain Requests</h2><p>Depending on the request prepared, some additional information might be added to make a deeper analysis. Those additional informations are specific informations related to device/sdk/platform that are reachable.</p><h3 id="h_01HJ5PA5GMQSE8ATC3FJ6VAGP3">Common Metrics</h3><p>Those additional informations are needed for Session, Crash Reporting and Remote Config requests. These are the common collected device metrics if they are available for the specific device/sdk/platform.</p><figure class="wysiwyg-table wysiwyg-table-align-left"><table class="table--bordered table--color-header">
<thead><tr style="height: 22px;">
<th style="height: 22px; text-align: left; vertical-align: middle; width: 25%;" scope="colGroup">Parameter Name</th>
<th style="height: 22px; text-align: left; vertical-align: middle; width: 75%;" scope="colGroup">Description</th>
</tr></thead>
<tbody>
<tr style="height: 22px;">
<td style="height: 22px; text-align: left; vertical-align: middle; width: 25%;">_device</td>
<td style="height: 22px; text-align: left; vertical-align: middle; width: 75%;">name of the device</td>
</tr>
<tr style="height: 22px;">
<td style="height: 22px; text-align: left; vertical-align: middle; width: 25%;">_os</td>
<td style="height: 22px; text-align: left; vertical-align: middle; width: 75%;">device OS</td>
</tr>
<tr style="height: 22px;">
<td style="height: 22px; text-align: left; vertical-align: middle; width: 25%;">_os_version</td>
<td style="height: 22px; text-align: left; vertical-align: middle; width: 75%;">device OS version</td>
</tr>
<tr style="height: 22px;">
<td style="height: 22px; text-align: left; vertical-align: middle; width: 25%;">_resolution</td>
<td style="height: 22px; text-align: left; vertical-align: middle; width: 25%;">resolution of the device/application</td>
</tr>
<tr style="height: 22px;">
<td style="height: 22px; text-align: left; vertical-align: middle; width: 25%;">_app_version</td>
<td style="height: 22px; text-align: left; vertical-align: middle; width: 75%;">application version</td>
</tr>
<tr style="height: 22px;">
<td style="height: 22px; text-align: left; vertical-align: middle; width: 25%;">_manufacturer</td>
<td style="height: 22px; text-align: left; vertical-align: middle; width: 75%;">device manufacturer</td>
</tr>
<tr style="height: 22px;">
<td style="height: 22px; text-align: left; vertical-align: middle; width: 25%;">_carrier</td>
<td style="height: 22px; text-align: left; vertical-align: middle; width: 75%;">device carrier if extractable by the SDK</td>
</tr>
<tr style="height: 22px;">
<td style="height: 22px; text-align: left; vertical-align: middle; width: 25%;">_orientation</td>
<td style="height: 22px; text-align: left; vertical-align: middle; width: 75%;">device orientation if exists</td>
</tr>
<tr>
<td style="text-align: left; vertical-align: middle; width: 25%;">_has_hinge</td>
<td style="text-align: left; vertical-align: middle; width: 75%;">device has hinge sensor, foldable (Only used by the Android SDK)</td>
</tr>
</tbody>
</table></figure><p> </p><h3 id="h_01HJ5QCQ99BYBMTZCSN5S3TSEV">Session Specific Metrics</h3><p>The following metrics are additional to the common metrics that sent with every begin session request. They are collected if they are available for the specific device/sdk/platform.</p><figure class="wysiwyg-table wysiwyg-table-align-left"><table class="table--bordered table--color-header">
<thead><tr style="height: 22px;">
<th style="height: 22px; text-align: left; vertical-align: middle; width: 25%;" scope="colGroup">Parameter Name</th>
<th style="height: 22px; text-align: left; vertical-align: middle; width: 75%;" scope="colGroup">Description</th>
</tr></thead>
<tbody>
<tr style="height: 22px;">
<td style="height: 22px; text-align: left; vertical-align: middle; width: 25%;">_locale</td>
<td style="height: 10px; text-align: left; vertical-align: middle; width: 75%;">locale of the device</td>
</tr>
<tr style="height: 22px;">
<td style="height: 22px; text-align: left; vertical-align: middle; width: 25%;">_density</td>
<td style="height: 10px; text-align: left; vertical-align: middle; width: 75%;">density of the screen</td>
</tr>
<tr style="height: 22px;">
<td style="height: 22px; text-align: left; vertical-align: middle; width: 25%;">_device_type</td>
<td style="height: 10px; text-align: left; vertical-align: middle; width: 75%;">device type</td>
</tr>
<tr style="height: 22px;">
<td style="height: 10px; text-align: left; vertical-align: middle; width: 25%;">_store</td>
<td style="height: 10px; text-align: left; vertical-align: middle; width: 75%;">package name or store name if collected by the SDK</td>
</tr>
<tr style="height: 22px;">
<td style="height: 10px; text-align: left; vertical-align: middle; width: 25%;">_ua</td>
<td style="height: 10px; text-align: left; vertical-align: middle; width: 75%;">User agent (Only used by the Web SDK)</td>
</tr>
<tr style="height: 22px;">
<td style="height: 10px; text-align: left; vertical-align: middle; width: 25%;">_browser</td>
<td style="height: 10px; text-align: left; vertical-align: middle; width: 75%;">Browser name (Only used by the Web SDK)</td>
</tr>
<tr style="height: 22px;">
<td style="height: 10px; text-align: left; vertical-align: middle; width: 25%;">_browser_version</td>
<td style="height: 10px; text-align: left; vertical-align: middle; width: 75%;">Browser version (Only used by the Web SDK)</td>
</tr>
</tbody>
</table></figure><p> </p><p>Here is an example of session begin request. This is URL decoded, when sending, data has to be URL encoded</p><pre class="wysiwyg-code-block"><code class="language-plaintext">https://xxx.server.ly/i?timestamp=1703164988058&amp;hour=14&amp;tz=180&amp;dow=4&amp;sdk_version=23.12.0&amp;sdk_name=CountlySDK&amp;app_key=APP_KEY&amp;device_id=DEVICE_ID&amp;av=1.0.0&amp;rr=0&amp;end_session=1&amp;session_duration=35&amp;metrics={
"_device": "CountlyDevice",
"_os": "MacOS",
"_os_version": "1.0.0",
"_resolution": "1080x1080",
"_app_version": "1.0.0",
"_manufacturer": "Countly",
"_carrier": "Countly-Mobile",
"_density": "XXHDPI",
"_locale": "en_US",
"_device_type": "web",
"_store": "ly.count.sdk",
"_orientation": "Horizontal",
"_ua": "Mozilla/5.0 (Macintosh; Intel Mac OS X x.y; rv:42.0) Gecko/20100101 Firefox/42.0",
"_browser": "Firefox",
"_browser_version": "42.0",
"_has_hinge": "true"
}</code></pre><h3 id="h_01HJ5V4WX0XFP7FC8ETDC3B96M">Crash Specific Metrics</h3><p>These metrics are automatically collected when a crash is reported manually or automatically if they are available for the specific device/sdk/platform.</p><figure class="wysiwyg-table wysiwyg-table-align-left"><table class="table--bordered table--color-header">
<thead><tr style="height: 22px;">
<th style="height: 22px; text-align: left; vertical-align: middle; width: 25%;" scope="colGroup">Parameter Name</th>
<th style="height: 22px; text-align: left; vertical-align: middle; width: 75%;" scope="colGroup">Description</th>
</tr></thead>
<tbody>
<tr style="height: 22px;">
<td style="height: 22px; text-align: left; vertical-align: middle; width: 25%;">_cpu</td>
<td style="height: 22px; text-align: left; vertical-align: middle; width: 75%;">CPU information of the device</td>
</tr>
<tr style="height: 22px;">
<td style="height: 22px; text-align: left; vertical-align: middle; width: 25%;">_opengl</td>
<td style="height: 22px; text-align: left; vertical-align: middle; width: 75%;">OpenGL information if exists</td>
</tr>
<tr style="height: 22px;">
<td style="height: 22px; text-align: left; vertical-align: middle; width: 25%;">_root</td>
<td style="height: 22px; text-align: left; vertical-align: middle; width: 75%;">Device root information if exists</td>
</tr>
<tr>
<td style="text-align: left; vertical-align: middle; width: 25%;">_ram_total</td>
<td style="height: 22px; text-align: left; vertical-align: middle; width: 75%;">Total RAM of the device</td>
</tr>
<tr style="height: 22px;">
<td style="height: 22px; text-align: left; vertical-align: middle; width: 25%;">_ram_current</td>
<td style="height: 22px; text-align: left; vertical-align: middle; width: 75%;">Current RAM of the device</td>
</tr>
<tr style="height: 22px;">
<td style="height: 22px; text-align: left; vertical-align: middle; width: 25%;">_disk_current</td>
<td style="height: 22px; text-align: left; vertical-align: middle; width: 75%;">Current disk of the device</td>
</tr>
<tr style="height: 22px;">
<td style="height: 22px; text-align: left; vertical-align: middle; width: 25%;">_bat</td>
<td style="height: 22px; text-align: left; vertical-align: middle; width: 75%;">Battery level of the device if exists</td>
</tr>
<tr style="height: 22px;">
<td style="height: 22px; text-align: left; vertical-align: middle; width: 25%;">_run</td>
<td style="height: 22px; text-align: left; vertical-align: middle; width: 75%;">Running time of the SDK</td>
</tr>
<tr>
<td style="text-align: left; vertical-align: middle; width: 25%;">_architecture</td>
<td style="height: 22px; text-align: left; vertical-align: middle; width: 75%;">CPU architecture if collected by the SDK</td>
</tr>
<tr style="height: 22px;">
<td style="height: 22px; text-align: left; vertical-align: middle; width: 25%;">_online</td>
<td style="height: 22px; text-align: left; vertical-align: middle; width: 75%;">Device online status if collected by the SDK</td>
</tr>
<tr style="height: 22px;">
<td style="height: 22px; text-align: left; vertical-align: middle; width: 25%;">_muted</td>
<td style="height: 22px; text-align: left; vertical-align: middle; width: 75%;">Device muted status if collected by the SDK</td>
</tr>
<tr style="height: 22px;">
<td style="height: 22px; text-align: left; vertical-align: middle; width: 25%;">_background</td>
<td style="height: 22px; text-align: left; vertical-align: middle; width: 75%;">Application in background status if collected by the SDK</td>
</tr>
<tr>
<td style="text-align: left; vertical-align: middle; width: 25%;">_executable_name</td>
<td style="height: 22px; text-align: left; vertical-align: middle; width: 75%;">Executable name (Only used by the iOS SDK)</td>
</tr>
<tr>
<td style="text-align: left; vertical-align: middle; width: 25%;">_build_uuid</td>
<td style="height: 22px; text-align: left; vertical-align: middle; width: 75%;">Build UUID (Only used by the iOS SDK)</td>
</tr>
<tr>
<td style="text-align: left; vertical-align: middle; width: 25%;">_app_build</td>
<td style="height: 22px; text-align: left; vertical-align: middle; width: 75%;">App build version (Only used by the iOS SDK)</td>
</tr>
</tbody>
</table></figure><p> </p><h3 id="h_01HJ5WD48B7TVTNP7TFY0646MK">Crash Data</h3><p>These parameters are automatically collected when a crash is reported manually or automatically if they are available for the specific device/sdk/platform.</p><figure class="wysiwyg-table wysiwyg-table-align-left"><table class="table--bordered table--color-header">
<thead><tr style="height: 22px;">
<th style="height: 22px; text-align: left; vertical-align: middle; width: 25%;" scope="colGroup">Parameter Name</th>
<th style="height: 10px; text-align: left; vertical-align: middle; width: 75%;">Description</th>
</tr></thead>
<tbody>
<tr style="height: 22px;">
<td style="height: 22px; text-align: left; vertical-align: middle; width: 25%;">_error</td>
<td style="height: 10px; text-align: left; vertical-align: middle; width: 75%;">error description</td>
</tr>
<tr style="height: 22px;">
<td style="height: 22px; text-align: left; vertical-align: middle; width: 25%;">_nonfatal</td>
<td style="height: 10px; text-align: left; vertical-align: middle; width: 75%;">whether crash is fatal or not</td>
</tr>
<tr style="height: 22px;">
<td style="height: 22px; text-align: left; vertical-align: middle; width: 25%;">_logs</td>
<td style="height: 10px; text-align: left; vertical-align: middle; width: 75%;">breadcrumbs if given</td>
</tr>
<tr style="height: 22px;">
<td style="height: 22px; text-align: left; vertical-align: middle; width: 25%;">_type</td>
<td style="height: 10px; text-align: left; vertical-align: middle; width: 75%;">type of the crash if given</td>
</tr>
<tr style="height: 22px;">
<td style="height: 22px; text-align: left; vertical-align: middle; width: 25%;">_name</td>
<td style="height: 10px; text-align: left; vertical-align: middle; width: 75%;">name of the crash if given</td>
</tr>
<tr style="height: 22px;">
<td style="height: 22px; text-align: left; vertical-align: middle; width: 25%;">_native_cpp</td>
<td style="height: 10px; text-align: left; vertical-align: middle; width: 75%;">true if it is a native crash (Only used by the Android SDK)</td>
</tr>
<tr style="height: 10px;">
<td style="height: 10px; text-align: left; vertical-align: middle; width: 25%;">_plcrash</td>
<td style="height: 10px; text-align: left; vertical-align: middle; width: 75%;">true if PL Crash Reporter enabled (Only used by the iOS SDK)</td>
</tr>
<tr style="height: 10px;">
<td style="height: 10px; text-align: left; vertical-align: middle; width: 25%;">_binary_images</td>
<td style="height: 10px; text-align: left; vertical-align: middle; width: 75%;">binary stack trace (iOS SDK)</td>
</tr>
</tbody>
</table></figure><p> </p><p>Here is an Example Crash Request:</p><pre class="wysiwyg-code-block"><code class="language-plaintext">https://xxx.server.ly/i?timestamp=1703164988058&amp;hour=14&amp;tz=180&amp;dow=4&amp;sdk_version=23.12.0&amp;sdk_name=CountlySDK&amp;app_key=APP_KEY&amp;device_id=DEVICE_ID&amp;av=1.0.0&amp;rr=0&amp;crash={
"_device":"Android SDK built for x86",
"_os":"Android",
"_os_version":"10",
"_resolution":"1080x2088",
"_app_version":"1.0.0",
"_manufacturer":"Google",
"_orientation":"Portrait",
"_carrier": "C-Mobile",
"_cpu":"x86",
"_opengl":"2",
"_root":"false",
"_ram_total":"1994",
"_ram_current":"213",
"_disk_total":"2162",
"_disk_current":"32",
"_bat":"100.0",
"_run":"6",
"_architecture":"arch",
"_online":"true",
"_muted":"false",
"_background":"false",
"_executable_name":"name",
"_build_uuid":"uuid",
"_app_build":"1.0",
"_error":"java.lang.Exception: RangeError (index): Invalid value: Not in inclusive range 0..2: 10\n\tat ly.count.dart.countly_flutter.CountlyFlutterPlugin.onMethodCall(CountlyFlutterPlugin.java:340)\n\tat io.flutter.plugin.common.MethodChannel$IncomingMethodCallHandler.onMessage(MethodChannel.java:8)\n\tat io.flutter.embedding.engine.dart.DartMessenger.invokeHandler(DartMessenger.java:295)\n\tat io.flutter.embedding.engine.dart.DartMessenger.lambda$dispatchMessageToQueue$0$io-flutter-embedding-engine-dart-DartMessenger(DartMessenger.java:322)\n\tat io.flutter.embedding.engine.dart.DartMessenger$$ExternalSyntheticLambda0.run(Unknown Source:12)\n\tat android.os.Handler.handleCallback(Handler.java:883)\n\tat android.os.Handler.dispatchMessage(Handler.java:100)\n\tat android.os.Looper.loop(Looper.java:214)\n\tat android.app.ActivityThread.main(ActivityThread.java:7356)\n\tat java.lang.reflect.Method.invoke(Native Method)\n\tat com.android.internal.os.RuntimeInit$MethodAndArgsCaller.run(RuntimeInit.java:492)\n\tat com.android.internal.os.ZygoteInit.main(ZygoteInit.java:930)\n",
"_nonfatal":"false"
"_logs":"logs",
"_type":"crash",
"_name":"error",
"_native_cpp":"true",
"_plcrash":"plcrash",
"_binary_images":"110001101"
}</code></pre><h3 id="h_01HPESKH8V516CA88CAS7WMBFX">Push Notifications</h3><p>If push notifications are used:</p><p>- The device's push notification token</p><p>- If the user clicks on the notification, then the time of the click and on which button the user has clicked.</p><p>- On websites, the browser's push subscription (the address of that browser's push service and its encryption keys) and the browser language.</p><h3 id="h_01HPESKH8VNH2XD445P52DYHAW">View Tracking</h3><p>If automatic view tracking is enabled, it will collect:</p><p>- activity class name. (Only for the Android SDK)</p><h3 id="h_01HPESKH8VSFD5SA3H80W14PXC">User Feedback</h3><p>If feedback or rating widgets are used, it will collect the users' input and the time of the widget's completion.</p><h3 id="h_01HPESKH8VJDJ9VGZ1S7NHWWP0">Events</h3><p>* When events are recorded, the following information is collected:<br>- Time of event<br>- Current hour<br>- Current day of the week</p><h3 id="h_01HPESKH8VHB889KQX4JQA1KHM">User Consent</h3><p>If the consent feature is used, the SDK will collect and send what consent has been given to the SDK or removed from the SDK.</p><h3 id="h_01M4ZYYB41NDKYRFH0BVHM5Y02">SDK Diagnostics</h3><p>Only when an operator requests it for a specific user from the SDK Debugger in the dashboard (Web SDK 26.8.0 and later; see <a href="https://support.countly.com/hc/en-us/articles/360037441932#h_01M4ZQ05C3VXFJQRBJK0ZBWYKQ" target="_blank" rel="noopener noreferrer">SDK Log Gathering</a> and <a href="https://support.countly.com/hc/en-us/articles/360037441932#h_01M4ZQ05C48HG03HFF8Z5K4KHX" target="_blank" rel="noopener noreferrer">Connection Test</a>):</p><p>- The SDK's own log lines, at the chosen log levels. When consent is required, a line is sent only with the consent of the feature it is about; other lines need the events and users consents.</p><p>- A connection test report: which Countly endpoints the device could reach, with the HTTP status and response time of each.</p><p>Any other information like data in custom events, location, user profile information or other manual requests depends on what the developer decides to provide and is not collected by the SDK itself.</p><h2 id="h_01HJ5XRSX13YGV6FBBXKVRGRZC">Device ID Sources</h2><p>By default all of the Countly SDKs uses their implementation of device id generation method if no developer supplied custom id is given during initialization. Here are the device id generation methods for each SDK:</p><p>- The Android SDK uses a random UUID as the generated ID</p><p>- The iOS SDK use a persistently stored random NSUUID string</p><p>- The Windows SDK uses:</p><ul>
<li data-list-item-id="ede306db883a09528ca9d87c993351f7d">
<strong>cpuId</strong> - [net35, net45] (we recommend against using this) uses the OS-provided CPU id info to generate a hash that is used as an id. It should be possible to generate the same id on a reinstall if the CPU stays the same. On virtual machines and Windows 10 devices are not guaranteed to be unique and generate the same id and therefore device id conflicts.</li>
<li data-list-item-id="e6091aaf6dcaea831fd17a3a4dd320925">
<strong>multipleWindowsFields</strong> - [net35, net45] uses multiple OS-provided fields (CPU id, disk serial number, windows serial number, windows username, mac address) to generate a hash that would be used as the device Id. This method should regenerate the same id on a reinstall, provided those source fields do not change.</li>
<li data-list-item-id="ed7fd69b07c2ac49124171b8097716ac7">
<strong>windowsGUID</strong> - [all platforms] generates a random GUID that will be used as a device id. Very high chance of being unique. Will generate a new id on a reinstall.</li>
</ul><p>- The Web SDK generates a random device id</p><p>- The Unity SDK uses SystemInfo.deviceUniqueIdentifier</p><p>- The Java SDK uses a random UUID</p><h1 id="sdk_internal_limits">SDK Internal Limits</h1><p>Countly SDKs have internal limits to prevent users from unintentionally sending large amounts of data to the server. If these limits are exceeded, the data will be truncated to keep it within the limit. Below, you can see these limits and which data they affect.</p><h2 id="h_01HSAPZS8AG66NMZ9TYT7X53XH">Key Length</h2><p>It is 128 characters maximum by default.</p><p>SDKs limit the maximum size of all user-set keys:</p><p>- Event names and Event segmentation keys</p><p>- View names and View segmentation keys</p><p>- Custom APM and network trace keys</p><p>- Custom APM trace metric keys</p><p>- Custom Crash segmentation keys</p><p>- Global View and Crash segmentation keys</p><p>- Custom User Property keys</p><p>- Custom User Property keys used in modifications (with mul, push, pull, set, increment, etc)</p><h2 id="h_01HSAQ3PHNMB8EESFQVMPZF9MB">Value Size</h2><p>It is 256 characters maximum by default.</p><p>SDKs limit the size of all user-set string segmentation (or their equivalent) values:</p><p>- Event and View segmentation values</p><p>- Custom Crash segmentation values</p><p>- Custom APM trace metric values</p><p>- Global View and Crash segmentation values</p><p>- Custom User Property values</p><p>- Custom User Property values used in modifications (with mul, push, pull, set, increment, etc)</p><p>- User Profile named key (username, email, etc) values (except the "picture" field, which has a limit of 4096 chars)</p><p>- Breadcrumb value</p><p>- Manual Feedback and Rating Widgets reporting fields</p><h2 id="h_01HSAQK4XYV5TSR6JA4J9CS5AX">Segmentation Value Count</h2><p>It is 100 developer-provided entries maximum by default.</p><p>SDKs limit the amount of user-set segmentation key-value pairs:</p><p>- Event and View segmentation count</p><p>- Custom Crash segmentation count</p><p>- Custom APM trace metric count</p><p>- Global View and Crash segmentation count</p><h2 id="h_01HSAQP1NDJBX33KZXE4GQVNJW">Breadcrumb Count</h2><p>It is 100 developer-provided entries maximum by default.</p><p>SDKs limit the amount of user-set breadcrumbs that can be recorded (exceeding deletes the oldest one)</p><h2 id="h_01HSAQR0WZQBZ5PYKJ75WAH642">Stack Trace Lines Per Thread</h2><p>It is 30 lines maximum by default.</p><p>SDKs limit the stack trace lines that would be recorded per thread</p><h2 id="h_01HSAQS6MEKXNMZ2FGCA7TG8Y3">Stack Trace Line Length</h2><p>It is 200 characters maximum by default.</p><p>SDKs limit the characters that are allowed per stack trace line (which limits the crash message length)</p><h1 id="h_01HABSX9KXYEPGX1AJ5F61Q18D">Using the Countly SDK's with iOS and Android Widgets and Watches</h1><p>With mobile devices, there are three different modalities that a user can interact with phone app, phone widget, and watch app. When designing a product that spans all three worlds, the goal is normally to track the user's lifecycle across all of them.</p><p>To perform this cross-modality tracking, care must be given that tracking is performed with the same device ID across all of them. If the device ID to which the event or session is attributed would not be the same across all devices and modalities, then the same user would be counted as a separate person on one of them.</p><p>This also means that if the user's device ID changes, this change needs to be synchronized across all modalities/apps.</p><p>This can be achieved in two general approaches:</p><ol>
<li data-list-item-id="ed65fb599e19d60d9f8f6a54f3f9e5da7">Performing data recording at each location separately - each modality integrates, configures, and initializes the Countly SDK separately. Device ID synchronization needs to be performed manually across all modalities. This would be accomplished either by using some platform-provided method to perform direct communication or using an external device (for example, a server) to perform a centralized exchange. Alternatively, every modality needs a way to create the same device ID without direct cross-synchronization.</li>
<li data-list-item-id="e3076b4898a0e5f9c86316f52e69e1e1f">Performing data recording at a central location and proxying data recording from each non-app modality eliminates the need for synchronization, as only one instance of the SDK is initialized and configured. Device ID changes are immediately taken into account when they happen. Since cross-device recording is centralized, views and sessions must be recorded manually. The main issue with this approach is that there will be times when the main app might be out of reach for proxy recording or might not be running.</li>
</ol><p>To differentiate from which modality the event came from, you can use a custom segmentation value that shows that. Every unique value would indicate a separate modality.</p><p><strong>Notes for Native iOS Integration</strong></p><p>The general recommendation is to have Countly integrated into each separate modality as that seems to present the least amount of issues. If the modalities used are from the same developer account, then an internal communication channel should be available to them. If they are not on the same developer account, an outside synchronization mechanism will need to be used.</p><p>For additional integration details, you will also have to look at <a href="https://support.countly.com/hc/en-us/articles/360037753511#h_01HAVHW0RTPMZFEQGNNNR3ERYK" target="_self">this</a> section.</p><p><strong>Notes for Native Android Integration</strong></p><p>Due to the way the SDK is currently designed, integrating the SDK in a widget will cause crashes. Therefore the recommendation is to proxy the tracking requests to the host application. Shared preferences could potentially be used to achieve this.</p><p>The SDK would be directly integrated with the watch modality, and then synchronization would be done with shared preferences.</p><p><strong>Notes for Flutter Integration</strong></p><p>If you have a Flutter app, there doesn't seem to be an easy way to integrate other modalities. To achieve that, you would need to create them using the native platform languages and integrate the native Countly SDKs. In that case, the recommendations from the previous sections would apply.</p><h1 id="h_01HVGFBX5BW5A1Z65NCZ0W4CVR">Push Notifications</h1><h2 id="h_01JDMZ7F8TKB254YF62DTWC2JP">How to Acquire Service Account File</h2><p>For Firebase Cloud Messaging (FCM) integration, you need a <strong>service account file</strong> to authenticate your requests. Follow these steps to acquire the file:</p><h3 id="h_01JJ9EJE30GA15WSADBYYAPGAK">1. Navigate to Google Cloud Console</h3><ul>
<li data-list-item-id="eef6c1185f2137431cdf3423a75273313">Open <a href="https://console.cloud.google.com/" target="_blank" rel="noopener noreferrer">Google Cloud Console</a>.</li>
<li data-list-item-id="e9ecf543ef5f40ce27ae89fc614831f9f">Ensure you are logged in with the Google account that has access to your Firebase project.</li>
</ul><h3 id="h_01JJ9EJE30YVB74JEKD89X3BYY">2. Select Your Project</h3><ul><li data-list-item-id="eb8c269a20618201e22a0787486bd1590">From the <strong>Project Selector</strong> dropdown in the top navigation bar, select your Firebase project.</li></ul><h3 id="h_01JJ9EJE30A9K16B08NR2X2JZ8">3. Access Service Accounts</h3><ul>
<li data-list-item-id="eefdd17cac4bd9b692f00fb6e04679462">In the left-hand navigation menu, go to <strong>IAM &amp; Admin Service Accounts</strong>.</li>
<li data-list-item-id="e01d79c6041326ee2f4f54fae103a076e">Look for the service account named <code>firebase-adminsdk-<em>random-characters</em>@<em>project-id</em>.iam.gserviceaccount.com</code>.</li>
</ul><h3 id="h_01JJ9EJE30Z29DST6V7ABYKPST">4. Create a Private Key</h3><ul>
<li data-list-item-id="e59bb454439ee9c9aea757bb94de5d983">Next to the service account, click the <strong>Actions</strong> menu (three dots).</li>
<li data-list-item-id="e095f92e369e6def3ee57c7a4d4b274c5">Select <strong>Manage keys</strong>.</li>
<li data-list-item-id="ea516783c79697719d9f200a9143d0315">Click <strong>Add Key</strong> &gt; <strong>Create new key</strong>.</li>
<li data-list-item-id="e06eb14cc6459783d9750de6e00604dd6">Choose the <strong>JSON</strong> format and confirm by clicking <strong>Create</strong>.</li>
</ul><h3 id="h_01JJ9EJE30VBFVZFZEGZYSZT30">5. Download and Secure the File</h3><ul>
<li data-list-item-id="eb8c3a75428ed942a5ce38e6b8587d81d">The service account file will automatically download to your system as a <code>.json</code> file.</li>
<li data-list-item-id="e8157f08342c79bf4250af0b71fee4909">
<strong>Important:</strong> Store this file securely. Do not share it publicly or commit it to source control repositories.</li>
</ul><h2 id="h_01HVG9V1K7NQ90GAWMBNXC315K">How to Acquire FCM Key (Legacy)</h2><p>This guide will show you how to acquire the FCM key of an existing project from your Firebase <a href="https://console.firebase.google.com/">console</a>:</p><p>At your console click on your application to open the popup with the settings icon and click on it.</p><p><img src="https://support.countly.com/hc/article_attachments/16073397282204" alt="004.png"></p><p>This should open the project settings. Now, click on the "Cloud Messaging" section and you should be able to see "Cloud Messaging API (Legacy)" on your screen with a vertical "three dots icon" next to it.</p><p><img src="https://support.countly.com/hc/article_attachments/16073397286044" alt="005.png"></p><p>Clicking on that icon should reveal a link called "Manage API in Google Cloud Console.", go ahead and click on it.</p><p><img src="https://support.countly.com/hc/article_attachments/16073397288476" alt="006.png"></p><p>This will direct you to the "Cloud Messaging" API panel on Google Cloud Console. Now click on the "Enable" button to enable Legacy Cloud Messaging API.</p><p><img src="https://support.countly.com/hc/article_attachments/16073369069980" alt="007.png"></p><p>After these steps, return back to the "Cloud Messaging" section of your project and reload it. Your FCM key should appear. Now, you can copy the "Server Key" and use it in your Countly server.</p><p><img src="https://support.countly.com/hc/article_attachments/16073369071900" alt="008.png"></p><h1 id="h_05JJ9EJ330VBFVZRZEWZYSZT30">Backoff Mechanism</h1><p>To ensure stable communication with the server, the SDK includes a backoff mechanism designed to temporarily pause outgoing requests when the server appears to be under strain or unresponsive.</p><p>The SDK automatically triggers the backoff mechanism when <strong>all</strong> of the following conditions are met:</p><ol>
<li data-list-item-id="e7ab4b954cf9617e792fb889839dc2c0e">
<strong>Slow Server Response</strong><br>The response time from the server exceeds an acceptable threshold. (default 10 seconds) (30 seconds is request timeout)</li>
<li data-list-item-id="e395f6d2018be91dbb2b65c83946b800b">
<strong>Moderate Queue Size</strong><br>The number of requests currently stored in the queue is less than half of the maximum allowed capacity (default %50). This indicates that the queue is not congested but may grow if not controlled.</li>
<li data-list-item-id="e4dc4ee8e8b8d54963933e303aeab0d88">
<strong>Recent Request</strong><br>The request being evaluated is not too old. (default 24 hours)</li>
</ol><p>Once triggered, the SDK temporarily pauses sending new requests for a short period (default 60 seconds). This helps prevent unnecessary retries and reduces the risk of overloading the server when it is not responding in a timely manner. After the backoff period ends, the SDK resumes sending requests automatically if conditions have improved.</p><p>This mechanism is enabled by default to help manage server load more gracefully. However, it can be disabled via configuration if needed, depending on your specific use case or infrastructure requirements.</p>