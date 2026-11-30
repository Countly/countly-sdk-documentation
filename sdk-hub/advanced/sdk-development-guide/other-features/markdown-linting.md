---
title: "SDK Development Guide > Other Features > Markdown Linting"
id: 360037753291
url: https://support.countly.com/hc/en-us/articles/360037753291-SDK-Development-Guide
section: "Advanced"
edited_at: 2026-11-30T13:40:31Z
page: ../../sdk-development-guide.md
---

### Markdown Linting

To keep the Markdown files of every SDK (README, CHANGELOG and other documents) formatted the same way, SDK repositories check them with "markdownlint". Every SDK repository has the same ".markdownlint.json" at its root.

#### Installation

You can add the markdownlint command line tool to your project with npm:

`npm install markdownlint-cli --save-dev`

The package named "markdownlint" alone is the library behind the tool. It has no command, so the script under Usage doesn't run with it.

Another way is the markdownlint extension for Visual Studio Code, which reads the same config file.

#### Rules

Markdownlint has multiple rules that can be turned on, off or configured in a file called ".markdownlint.json". This file must be created at the root of the project with the following content. The comments only explain the rules: remove them in the real file, or name the file ".markdownlint.jsonc".

```text
{
    "MD001": true, /*Heading levels should increase one at a time*/
    "MD003": true, /*Use only one heading style in a document*/
    "MD004": true, /*Only one unordered list style should be used*/
    "MD005": true, /*List items should have same indentation at same level*/
    "MD007": { "indent": 2 }, /*Indent level as space*/
    "MD009": false, /*No white space at the end*/
    "MD010": false, /*No hard tab indentation*/
    "MD011": true, /*link syntax should not be reversed like (a)[a.com]*/
    "MD012": { "maximum": 1 }, /*No more than 1 blank line*/
    "MD013": { "line_length": 300 }, /*Max line length*/
    "MD014": false, /*Dollar sign should not be used consecutively for shell commands*/
    "MD018": true, /*There should be a space after heading hash*/
    "MD019": true, /*There should not be multiple spaces after heading hash*/
    "MD020": true, /*Closed atx style heading should have 1 space inside hashes*/
    "MD021": true, /*Closed atx style heading should not have multiple spaces inside hashes*/
    "MD022": false, /*Before and after a heading should be a blank line*/
    "MD023": true, /*Heading should not be indented*/
    "MD024": true, /*No duplicate sibling headings*/
    "MD025": true, /*Only one h1*/
    "MD026": true, /*No punctuation at the end of a heading except '?'*/
    "MD027": true, /*No more than 1 space after blockquote symbol*/
    "MD028": true, /*No separation of blockquotes with a blank line*/
    "MD029": true, /*Ordered list numbers should count up from 0 or 1, or all be 1*/
    "MD030": true, /*Only one space between the list marker and text*/
    "MD031": true, /*Before and after a fenced code block should be a blank line*/
    "MD032": false, /*Before and after a list should be a blank line*/
    "MD033": false, /*No raw HTML*/
    "MD034": false, /*URL should be surrounded with brackets*/
    "MD035": true, /*No inconsistent horizontal rules; ---, *** */
    "MD036": true, /*No emphasis instead of heading*/
    "MD037": true, /*No space between emphasis marker and the text*/
    "MD038": true, /*No space between backtick and text*/
    "MD039": true, /*No space inside link text*/
    "MD040": true, /*Fenced code blocks should have a language declared*/
    "MD041": false, /*First line in a file should be h1*/
    "MD042": true, /*No empty links*/
    "MD043": false, /*Declare a heading structure*/
    "MD044": true, /*Proper names should have the correct capitalization*/
    "MD045": true, /*Images should have alt text*/
    "MD046": true, /*Use indent or code fence alone*/
    "MD047": true, /*Files should end with a single newline character*/
    "MD048": true, /*Code fence style should be uniform*/
    "MD049": true, /*Emphasis style should be consistent*/
    "MD050": true, /*Strong style should be consistent*/
    "MD051": true, /*Link fragments should correspond to a heading*/
    "MD052": true, /*Reference links and images should use a label that is defined*/
    "MD053": true /*Link and image reference definitions should be needed*/
}
```

MD002 and MD006, which older versions of this config listed, no longer exist in markdownlint: MD041 (first line should be a top-level heading) and MD007 (list indentation) replaced them, and the tool ignores the old names.

To exclude certain files from being analyzed, you can create a ".markdownlintignore" at the project root. It uses the same patterns as ".gitignore", and lines starting with "#" are comments:

```text
# exclude the node_modules folder
/node_modules/
```

#### Usage

Then you can add the following text to your npm scripts in your package.json file:

`"lintMD": "markdownlint **/*.md --fix"`

This way you can use the markdown linter with the following code at your project root:

`npm run lintMD`

The "--fix" option corrects what it can by itself and lists the rest.

Instead, if you have only installed the VS Code extension, you can right click on your markdown file and press 'Format Document'. Or, if you want to automatically format when saving or pasting into a Markdown document, configure Visual Studio Code's editor.formatOnSave or editor.formatOnPaste settings like so:

`"[markdown]": { "editor.formatOnSave": true, "editor.formatOnPaste": true },`
