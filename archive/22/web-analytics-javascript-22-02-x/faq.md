---
title: "Web analytics (JavaScript) (22.02.X) > FAQ"
id: 8911877681945
url: https://support.countly.com/hc/en-us/articles/8911877681945-Web-analytics-JavaScript-22-02-X
section: "SDK Archive"
edited_at: 2026-10-30T20:43:21Z
page: ../web-analytics-javascript-22-02-x.md
---

## FAQ

### Can I integrate Countly Web SDK to my TypeScript Project

TypeScript is a strict syntactical superset of JavaScript. It helps you catch errors early by adding static typing to the language. It compiles down to basic JavaScript so it can be used anywhere JavaScript can run, whether Node.js or browser.

Countly Web SDK is written in basic JavaScript so it is compatible with your TypeScript projects by enabling allowJs in your project's tsconfig.json file. However as we use javascript features that can run in the browser, your project must also be runnable on the browser.
