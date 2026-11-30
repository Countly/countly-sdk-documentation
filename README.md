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

A Markdown page larger than 30 KB also has a folder of the same name, `<name>/`, with one file per section. Its `README.md` lists the sections in order, each with its size and the headings in it. A section larger than 30 KB has a folder of its own, in the same way. In a section file, the front matter names the article and the `page` line gives the path of the full page; links to headings point at the full page.

`llms.txt` lists every Markdown page with its size, its raw-file link and, for a page with parts, the link to its `README.md`.

A file keeps its path when the title of its article changes: `tools/article-paths.json` records the path of each article ID. To rename a file, change its path there; the next sync moves the files. An article that moves to another section or major version takes the name of its new place.

## For AI agents

1. Start from `https://raw.githubusercontent.com/Countly/countly-sdk-documentation/master/llms.txt`.
2. Read the `.md` files, not the `.html` files.
3. For a large page, read its `README.md` first, then open only the part you need.
4. For an app on an earlier SDK version, use the page in `archive/<major>/` whose title names that version.

## Changes

Change the articles in the help center, not here: the next sync replaces edits made in this repository. To report a problem in the documentation, open an issue.

`tools/sync_help_center.py` builds the copy, `tools/html_to_markdown.py` writes the Markdown files, and `tools/split_markdown.py` divides the large pages into parts. Run `python tools/sync_help_center.py --check` to compare this repository with the help center, and `python -m unittest discover -s tools` for the tests.

## SDK repositories

[SDK Repos and Features](sdk-hub/sdk-specs/sdk-repos-and-features.md) lists the repository of each SDK and the features it supports.

## License

The documentation text is licensed under [CC BY 4.0](LICENSE). Code samples and the tools in this repository are licensed under the [MIT License](LICENSE-CODE).
