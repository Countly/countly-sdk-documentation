---
title: "A Deeper Look at SDK Concepts > Preparing Your App for Symbolication"
id: 9290669873305
url: https://support.countly.com/hc/en-us/articles/9290669873305-A-Deeper-Look-at-SDK-Concepts
section: "Advanced"
edited_at: 2026-12-28T09:27:08Z
page: ../a-deeper-look-at-sdk-concepts.md
---

## Preparing Your App for Symbolication

This section will guide you through the Android, iOS, and JavaScript symbolication processes.

### Android

Android's official tool for code shrinking and obfuscation is called ProGuard. A detailed description of its usage can be found [here](https://developer.android.com/studio/build/shrink-code.html). There is also a paid tool with additional features called [DexGuard](https://www.guardsquare.com/en/dexguard). Both ProGuard and DexGuard can be used for Countly crash symbolication. Currently, we do not support any other Android obfuscation libraries.

If you are using Android Studio for development, the mapping files will not be produced when you make instant runs. For them to appear, you will either need to generate a signed APK or go to **Build > Generate Bundle(s) / APK(s) > Generate APK(s)**.

After the build is complete, the symbol file called `mapping.txt` can be found under `<module-name>/build/outputs/mapping/release/` or `<module-name>/build/outputs/mapping/debug/`, depending on how you initiate the build process.

#### ProGuard Rules

You can add some rules to ProGuard (or DexGuard) and modify how it runs. These rules should be added to the **proguard-rules.pro** file. You may find more information in the ProGuard [manual](https://www.guardsquare.com/manual/configuration/usage).

For the best symbolication results, you should include this line in your ProGuard rule file:

```text
-keepattributes SourceFile,LineNumberTable
```

To include also the source file name in the symbolication results, we recommend not to have the following line in your proguard file:

```text
-renamesourcefileattribute SourceFile
```

### iOS

The symbol file is a dSYM file for iOS.

- A dSYM file is Apple's standard Mach-O file which contains debug symbols for a given build.
- It includes debug symbols for all architectures used for the build (e.g. armv7, arm64).
- Its size may vary depending on the original source code and libraries used in the project.
- It is a file-like folder structure, and actual dSYM data is in the binary file `AppName.app.dSYM/Contents/Resources/DWARF/AppName`.

#### dSYM Location

First of all, for each executable target (main app, extensions, and Cocoa Touch Frameworks) in the project, a separate dSYM file is generated when the project is built. The dSYM location depends on the build settings. By default, it is defined by `$DWARF_DSYM_FOLDER_PATH` Xcode Environment Variable.

An example location is: `~/Library/Developer/Xcode/DerivedData/AppName-abcdef0123456789/Build/Products/Release-iphoneos/AppName.app.dSYM`

In addition, if you use the `Product > Archive` option in Xcode to create the `.xcarchive` of your app, you may find a dSYM already created inside the `.xcarchive`. By default, its location is: `~/Library/Developer/Xcode/Archives/YYYY-MM-DD/AppName DD-MM-YYYY, HH.mm.xcarchive/dSYMs`

#### Automatic dSYM Upload

For automatic dSYM, please see the Countly iOS SDK documentation [here](https://support.countly.com/hc/en-us/articles/360037753511#h_01HAVHW0RN851W5J4BQX3FN938).

### JavaScript

In order to symbolicate errors, we need a source map file. We will try to lay out how you can produce a source map file for builds that use Webpack, you can also consult your build tool's documentation on how to generate one for your builds.

So, for this demonstration, we will use the [sample frontend application](https://github.com/Countly/countly-sdk-web/tree/master/examples/Symbolication) that is available in the Countly Web SDK repository. It is a simple project with just one source file `src/index.js` that imports a third-party dependency, the Countly SDK, and binds a couple of buttons to throw errors.

```javascript
import Countly from "countly-sdk-web"

Countly.init({
  app_key: "YOUR_APP_KEY",
  app_version: "1.0",
  url: "https://try.count.ly",
  debug: true
});

//track sessions automatically
Countly.track_sessions();

//track pageviews automatically
Countly.track_pageview();

//track any clicks to webpages automatically
Countly.track_clicks();

//track link clicks automatically
Countly.track_links();

//track form submissions automatically
Countly.track_forms();

//track javascript errors
Countly.track_errors();

//let's cause some errors
function cause_error(){
  undefined_function();
}

window.onload = function() {
  document.getElementById("handled_error").onclick = function handled_error(){
    Countly.add_log('Pressed handled button'); 
    try {
      cause_error();
    } catch(err){
      Countly.log_error(err)
    }
  };

  document.getElementById("unhandled_error").onclick = function unhandled_error(){
    Countly.add_log('Pressed unhandled button'); 
    cause_error();
  };
}
```

We also have a webpack configuration that takes this source file, resolves its import, and minifies the resulting file, creating a single minified file **dist/main.js**. Also, note that we've set the [devtool](https://webpack.js.org/configuration/devtool/) option to `hidden-source-map` which means webpack will generate a source map file but will not reference it in the **main.js** file. This is typically ideal for production environments where you don't need to inspect the underlying code in the browser. You might want to go with `source-map` in development environments, it *will* reference the source map file in **main.js** and ease debugging in the browser.

```javascript
const path = require('path');
const webpack = require('webpack');
const TerserPlugin = require('terser-webpack-plugin');

module.exports = {
  mode: 'development',
  plugins: [new webpack.ProgressPlugin()],
  devtool: "hidden-source-map",

  module: {
    rules: [{
      test: /\.(js|jsx)$/,
      include: [path.resolve(__dirname, 'src')],
      loader: 'babel-loader'
    }]
  },

  optimization: {
    minimize: true,
    minimizer: [new TerserPlugin()],
  },

  output: {
    devtoolModuleFilenameTemplate: '[resource-path]',
    devtoolFallbackModuleFilenameTemplate: '[absolute-resource-path]'
  }
};
```

Run webpack with `npx`. It uses the webpack package that is installed with your project:

```bash
$ npx webpack
asset main.js 193 KiB [emitted] [minimized] (name: main) 2 related assets
runtime modules 850 bytes 4 modules
cacheable modules 735 KiB
  ./src/index.js 997 bytes [built] [code generated]
  ./node_modules/countly-sdk-web/lib/countly.js 734 KiB [built] [code generated]
webpack 5.114.4 compiled successfully in 4389 ms
```

Webpack produces the **main.js** file along with its source map file, **main.js.map**:

```text
dist/
├── main.js
├── main.js.LICENSE.txt
└── main.js.map
```

Now, upload that source map file to your Countly server.
