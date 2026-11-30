# Changelog

## 2026-11-30

* !! Major breaking change !! The repository is now a copy of the help-center SDK Hub and SDK Archive, and the file paths changed:
  * the current SDK documentation is in `sdk-hub/sdk-specs/`, for example `sdk-hub/sdk-specs/android.md` instead of `android/current.md`,
  * earlier versions are in `archive/<major>/`, for example `archive/25/android-25-4.md` instead of `android/25.4.md`,
  * each article has a Markdown file (`.md`) and the help center's HTML (`.html`); the `.md` files used to hold HTML,
  * the per-SDK folders, their `current.md` and `next.md` files, and the images they used are removed. The articles load their images from the help center.
* Added a README, the CC BY 4.0 license for the text and the MIT license for code samples and tools.
* A Markdown page larger than 30 KB now also has a folder of the same name with one file per section and a `README.md` that lists them, for example `sdk-hub/sdk-specs/android/README.md`. A section larger than 30 KB is divided again in its own folder. The full pages stay where they are.
* Added `llms.txt`, a list of every Markdown page with its size and raw-file link, for AI agents.
* A file now keeps its path when the title of its article changes. `tools/article-paths.json` records the path of each article.
