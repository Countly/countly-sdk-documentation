# Changelog

## 2026-11-30

* !! Major breaking change !! The repository is now a copy of the help-center SDK Hub and SDK Archive, and the file paths changed:
  * the current SDK documentation is in `sdk-hub/sdk-specs/`, for example `sdk-hub/sdk-specs/android.md` instead of `android/current.md`,
  * earlier versions are in `archive/<major>/`, for example `archive/25/android-25-4.md` instead of `android/25.4.md`,
  * each article has a Markdown file (`.md`) and the help center's HTML (`.html`); the `.md` files used to hold HTML,
  * the per-SDK folders, their `current.md` and `next.md` files, and the images they used are removed. The articles load their images from the help center.
* Added a README, the CC BY 4.0 license for the text and the MIT license for code samples and tools.
