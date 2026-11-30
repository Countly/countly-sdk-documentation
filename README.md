# Countly SDK documentation

A read-only copy of the Countly SDK documentation on the Countly help center: the [SDK Hub](https://support.countly.com/hc/en-us/sections/360007310512-SDK-Hub) and the [SDK Archive](https://support.countly.com/hc/en-us/sections/24303417628828-SDK-Archive).

The help center is the source. A daily job reads its public API and opens a pull request here when an article changed, so every change to the documentation shows up as a reviewable diff.

## Layout

| Folder | Content |
|---|---|
| `sdk-hub/` | SDK Hub Introduction and Getting Started with SDKs |
| `sdk-hub/quick-access/` | Short guides per feature, with code for every SDK |
| `sdk-hub/integrating-features/` | Step-by-step guides: push notifications, journeys, remote config, A/B testing, feedback widgets |
| `sdk-hub/sdk-specs/` | The full documentation of each SDK, for its current version |
| `sdk-hub/advanced/` | SDK concepts and the SDK development guide |
| `archive/<major>/` | Documentation of earlier SDK versions, by major version (`26` holds the 26.x releases) |
| `archive/legacy/` | Documentation of SDKs that are no longer maintained |

Each article has two files:

- `<name>.md`: Markdown, for reading on GitHub and by AI agents. It starts with the article's title, ID, help-center URL, section and last edit time. Tabbed content follows each tab's label, the code of the Quick Access guides follows the names of the SDKs it is for, and callouts are GitHub alerts.
- `<name>.html`: the article body exactly as the help center stores it.

## Changes

Change the articles in the help center, not here: the next sync replaces edits made in this repository. To report a problem in the documentation, open an issue.

`tools/sync_help_center.py` builds the copy, and `tools/html_to_markdown.py` writes the Markdown files. Run `python tools/sync_help_center.py --check` to compare this repository with the help center, and `python -m unittest discover -s tools` for the tests.

## SDK repositories

[SDK Repos and Features](sdk-hub/sdk-specs/sdk-repos-and-features.md) lists the repository of each SDK and the features it supports.

## License

The documentation text is licensed under [CC BY 4.0](LICENSE). Code samples and the tools in this repository are licensed under the [MIT License](LICENSE-CODE).
