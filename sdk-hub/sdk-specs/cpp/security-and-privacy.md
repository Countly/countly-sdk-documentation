---
title: "C++ > Security and Privacy"
id: 4416163384857
url: https://support.countly.com/hc/en-us/articles/4416163384857-C
section: "SDK Specs"
edited_at: 2026-11-30T13:15:46Z
page: ../cpp.md
---

## Security and Privacy

### Parameter Tamper Protection

You may set an optional `salt` to be used for calculating the checksum of requested data which will be sent with each request, using the `&checksum` field. You will need to set the exact same `salt` on the Countly server. If the `salt` on the Countly server is set, all requests would be checked for the validity of the `&checksum` the field before being processed.

```cpp
cly::Countly::getInstance().setSalt("salt");
```

You can also manually calculate the checksum for request data using:

```cpp
std::string checksum = cly::Countly::getInstance().calculateChecksum("salt", "request_data");
```

### Software Bill of Materials (SBOM)

Starting with version 26.8.0, every SDK release on GitHub includes a CycloneDX SBOM (`countly-sdk-cpp-<version>.cdx.json`) with a signed attestation. Because the SDK is distributed as source and its dependency set varies with CMake options, the SBOM lists every component the SDK can pull in, and each component states which CMake option includes it. See the SECURITY.md file in the repository for details, or generate an SBOM for your own checkout with `python3 scripts/generate_sbom.py`.
