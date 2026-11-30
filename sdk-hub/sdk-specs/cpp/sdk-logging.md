---
title: "C++ > SDK Logging"
id: 4416163384857
url: https://support.countly.com/hc/en-us/articles/4416163384857-C
section: "SDK Specs"
edited_at: 2026-11-30T13:15:46Z
page: ../cpp.md
---

## SDK Logging

The first thing you should do while integrating our SDK is to enable logging. If logging is enabled, then our SDK will print out debug messages about its internal state and about encountered problems.

Set `setLogger(logger_function)` on the `Countly` object to enable logging:

```cpp
void printLog(cly::LogLevel level, const string& msg) {...}
...

void (*logger_function)(cly::LogLevel level, const std::string& message);
logger_function = printLog;
cly::Countly::getInstance().setLogger(logger_function);
```

The `LogLevel` enum has the following values:

- `cly::LogLevel::DEBUG` - Detailed information for debugging.
- `cly::LogLevel::INFO` - General information about SDK operations.
- `cly::LogLevel::WARNING` - Warnings about potential issues.
- `cly::LogLevel::ERROR` - Error conditions.
- `cly::LogLevel::FATAL` - Critical errors that prevent SDK operation.
