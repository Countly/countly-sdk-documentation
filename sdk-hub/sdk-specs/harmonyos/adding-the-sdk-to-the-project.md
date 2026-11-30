---
title: "HarmonyOS > Adding the SDK to the Project"
id: 27089854037276
url: https://support.countly.com/hc/en-us/articles/27089854037276-HarmonyOS
section: "SDK Specs"
edited_at: 2026-05-20T08:48:07Z
page: ../harmonyos.md
---

## Adding the SDK to the Project

The SDK is distributed as a prebuilt `.har` attached to [GitHub Release](https://github.com/Countly/countly-sdk-hos/releases/tag/26.1.0).

Download `countly-sdk-hos-26.1.0.har` from the published release. Optionally verify the artifact against the published `.sha256`:

```bash
shasum -a 256 -c countly-sdk-hos-26.1.0.har.sha256
```

Drop the file into your application module, for example `entry/libs/countly-sdk-hos-26.1.0.har`. And, reference it from your module-level `oh-package.json5`:

```json
{
  "dependencies": {
    "countly-sdk-hos": "file:./libs/countly-sdk-hos-26.1.0.har"
  }
}
```

If you prefer to vendor the SDK directly, clone the repository into your project's `libs` folder and reference it as a local path:

```json
{
  "dependencies": {
    "countly-sdk-hos": "file:../libs/countly-sdk-hos"
  }
}
```
