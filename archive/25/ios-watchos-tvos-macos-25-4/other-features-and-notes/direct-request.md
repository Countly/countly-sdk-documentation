---
title: "iOS, watchOS, tvOS & macOS (25.4) > Other Features and Notes > Direct Request"
id: 25602113670044
url: https://support.countly.com/hc/en-us/articles/25602113670044-iOS-watchOS-tvOS-macOS-25-4
section: "SDK Archive"
edited_at: 2026-11-03T19:15:27Z
page: ../../ios-watchos-tvos-macos-25-4.md
---

### Direct Request

The `addDirectRequest` method allows you to send custom key/value pairs directly to your Countly server. This method accepts a dictionary with string key/value pairs as its parameter. In order to use this method effectively, you will need to convert any data that you wish to send (such as dictionaries or arrays) into a URL encoded string before passing it to the method.

Here is a detailed example usage of `addDirectRequest`:

**Objective-C**

```objectivec
- (void) sendDirectRequest {
  NSMutableDictionary *requestMap = [[NSMutableDictionary alloc] init];
  requestMap[@"city"] = @"Istanbul";
  requestMap[@"country_code"] = @"TR";
  requestMap[@"ip_address"] = @"41.0082,28.9784";

  NSMutableDictionary *event = [[NSMutableDictionary alloc] init];
  event[@"key"] = @"test";
  event[@"count"] = @"201";
  event[@"sum"] =  @"2010";
  event[@"dur"] = @"2010";

  NSMutableDictionary *ffJson = [[NSMutableDictionary alloc] init];
  ffJson[@"type"] = @"FF";
  ffJson[@"start_time"] = [NSNumber numberWithInt:123456789];
  ffJson[@"end_time"] = [NSNumber numberWithInt:123456789];

  NSMutableDictionary *skipJson = [[NSMutableDictionary alloc] init];
  skipJson[@"type"] = @"skip";
  skipJson[@"start_time"] = [NSNumber numberWithInt:123456789];
  skipJson[@"end_time"] = [NSNumber numberWithInt:123456789];

  NSMutableDictionary *resumeJson = [[NSMutableDictionary alloc] init];
  resumeJson[@"type"] = @"resume_play";
  resumeJson[@"start_time"] = [NSNumber numberWithInt:123456789];
  resumeJson[@"end_time"] = [NSNumber numberWithInt:123456789];

  NSMutableArray *trickPlay = [[NSMutableArray alloc] init];
  [trickPlay addObject:ffJson];
  [trickPlay addObject:skipJson];
  [trickPlay addObject:resumeJson];

  NSMutableDictionary *segmentation = [[NSMutableDictionary alloc] init];
  segmentation[@"trickplay"] =  trickPlay;
  event[@"segmentation"] = segmentation;

  NSMutableArray *events = [[NSMutableArray alloc] init];
  [events addObject:event];

  NSString *eventsString = [self toString:events];

  requestMap[@"events"]  = eventsString.cly_URLEscaped;
  [Countly.sharedInstance addDirectRequest:requestMap];   
}

- (NSString *) toString: (id) dictionaryOrArrayToOutput  {
  NSError *error;
  NSData *jsonData = [NSJSONSerialization dataWithJSONObject:dictionaryOrArrayToOutput
                                                     options:0
                                                       error:&error];
  NSString *jsonString = @"";
  if (! jsonData) {
    NSLog(@"Got an error: %@", error);

  } else {
    jsonString = [[NSString alloc] initWithData:jsonData encoding:NSUTF8StringEncoding];
  }
  return jsonString;
}
```

**Swift**

```swift
func sendDirectRequest() {
    var requestMap = [String: Any]()
    requestMap["city"] = "Istanbul"
    requestMap["country_code"] = "TR"
    requestMap["ip_address"] = "41.0082,28.9784"

    var event = [String: Any]()
    event["key"] = "test"
    event["count"] = "201"
    event["sum"] =  "2010"
    event["dur"] = "2010"

    var ffJson = [String: Any]()
    ffJson["type"] = "FF"
    ffJson["start_time"] = NSNumber(value: 123456789)
    ffJson["end_time"] = NSNumber(value: 123456789)

    var skipJson = [String: Any]()
    skipJson["type"] = "skip"
    skipJson["start_time"] = NSNumber(value: 123456789)
    skipJson["end_time"] = NSNumber(value: 123456789)

    var resumeJson = [String: Any]()
    resumeJson["type"] = "resume_play"
    resumeJson["start_time"] = NSNumber(value: 123456789)
    resumeJson["end_time"] = NSNumber(value: 123456789)

    var trickPlay = [[String: Any]]()
    trickPlay.append(ffJson)
    trickPlay.append(skipJson)
    trickPlay.append(resumeJson)

    var segmentation = [String: Any]()
    segmentation["trickplay"] =  trickPlay
    event["segmentation"] = segmentation

    var events = [[String: Any]]()
    events.append(event)

    let eventsString = toString(dictionaryOrArrayToOutput: events)

    if let eventsEscaped = eventsString.addingPercentEncoding(withAllowedCharacters: .urlQueryAllowed) {
        requestMap["events"] = eventsEscaped
        Countly.sharedInstance()?.addDirectRequest(requestMap)
    }
}

func toString(dictionaryOrArrayToOutput: Any) - String {
    var jsonString = ""
    do {
        let jsonData = try JSONSerialization.data(withJSONObject: dictionaryOrArrayToOutput, options: [])
        jsonString = String(data: jsonData, encoding: .utf8) ?? ""
    } catch let error {
        print("Got an error: \(error)")
    }
    return jsonString
}
```
