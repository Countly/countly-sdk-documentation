---
title: "Swift > User Feedback"
id: 31734326636572
url: https://support.countly.com/hc/en-us/articles/31734326636572-Swift
section: "SDK Specs"
edited_at: 2026-11-30T13:08:52Z
page: ../swift.md
---

## User Feedback

Feedback widgets (surveys, NPS, and ratings) are made in Countly and shown in a web view, so they are available on iOS, visionOS, and macOS. Learn more about them [here](https://support.countly.com/hc/en-us/articles/4652903481753).

### Feedback Widgets

Show a widget by its ID, name, or tag. Without one, the first widget of that type is shown:

```swift
let feedback = Countly.shared.feedback
feedback.presentNPS()
feedback.presentSurvey("onboarding")
feedback.presentRating("app_rating") { state in
    switch state {
    case .appeared: print("Shown")
    case .closed: print("Closed")
    case .failed: print("Could not be shown")
    @unknown default: break
    }
}
```

To pick a widget yourself, get the list of widgets available to the user and present one:

```swift
Countly.shared.feedback.getAvailableFeedbackWidgets { widgets, error in
    guard let widget = widgets?.first(where: { $0.type == .survey }) else { return }
    widget.present { state in
        print(state.rawValue)
    }
}
```

#### Manual Reporting

To show the questions in your own interface, get the widget's data and record the answer. An NPS answer needs a whole number `rating` from 0 to 10, and a rating from 1 to 5:

```swift
Countly.shared.feedback.getAvailableFeedbackWidgets { widgets, _ in
    guard let widget = widgets?.first(where: { $0.type == .nps }) else { return }
    widget.getWidgetData { data, error in
        widget.recordResult(["rating": 9, "comment": "Great"])
    }
}
```

Recording `nil` reports the widget as closed without an answer.

### Star Rating

The legacy rating widget can be reported with your own interface. It needs a rating from 1 to 5 and the star rating consent:

```swift
Countly.shared.feedback.recordRatingWidget(id: "WIDGET_ID", rating: 4, email: "user@domain.com", comment: "Nice", userCanBeContacted: true)
```
