---
title: "React Native (Bridge) (20.04) > Native C++ Crash Reporting"
id: 900003765726
url: https://support.countly.com/hc/en-us/articles/900003765726-React-Native-Bridge-20-04
section: "SDK Archive"
edited_at: 2026-05-19T16:00:54Z
page: ../react-native-bridge-20-04.md
---

## Native C++ Crash Reporting

If you have some C++ libraries in your Android app, the React Native Bridge SDK allows you to record possible crashes in your Countly server by integrating the `sdk-native`developed within our [Android SDK](https://github.com/Countly/countly-sdk-android). You may receive more information on how this works [here](https://resources.count.ly/docs/countly-sdk-for-android#section-native-c-crash-reporting).

As this feature is optional, you will need to uncomment some parts in our SDK files in order to make it available. First, go to `android/build.gradle`and add the package dependency (all file paths in this section are given relative to the `countly-sdk-react-native-bridge`which was `npm`installed above):

```bash
dependencies {
    implementation 'ly.count.android:sdk-native:19.02.3'    
}
```

Next, uncomment the following in the `android/src/main/java/ly/count/android/sdk/react/CountlyReactNative.java`file:

```java
import ly.count.android.sdknative.CountlyNative;
    
@ReactMethod
  public void initNative(){
  CountlyNative.initNative(getReactApplicationContext());
}
	
@ReactMethod
  public void testCrash(){
  CountlyNative.crash();
}
```

Now modify `Countly.js`to connect from JS to these new methods:

```javascript
Countly.initNative = function(){
    CountlyReactNative.initNative();
}

Countly.testCrash = function(){
    CountlyReactNative.testCrash();
}
```

If you are using our sample app in `example/App.js`, you may also uncomment the following parts in it for easy testing:

```javascript
initNative(){
  Countly.initNative();
};

testCrash(){
  Countly.testCrash();
}

// ...

            < Button onPress = { this.initNative } title = "Init Native" color = "#00b5ad"> 
            < Button onPress = { this.testCrash } title = "Test Native Crash" color = "crimson">
```

We suggest calling `Countly.initNative()`; as soon as your app is initialized to be able to catch setup time crashes. Sending crash dump files to the server will be taken care of by the Android SDK during the next app initialization. We also provide a gradle plugin which automatically uploads symbol files to your server (these are needed for the symbolication of crash dumps). You may integrate it to your React Native project as explained in the relevant Android documentation [page](https://resources.count.ly/docs/countly-sdk-for-android#section-native-c-crash-reporting).

This is what the debug logs will look like if you are going to use this feature:

```text
$ adb logcat -s Countly:V countly_breakpad_cpp:V

# when Countly.initNative() is called 

D/countly_breakpad_cpp(123): breakpad initialize succeeded. dump files will be saved at /Countly/CrashDumps

# when a crash occurs (you may trigger one by Countly.testCrash())

D/countly_breakpad_cpp(123): DumpCallback started
D/countly_breakpad_cpp(123): DumpCallback ==> succeeded path=/Countly/CrashDumps/30f6d9b8-b3b2-1553-2efe0ba2-36588990.dmp

# when app is run again after the crash 

D/Countly (124): Initializing...
D/Countly (124): Checking for native crash dumps
D/Countly (124): Native crash folder exists, checking for dumps
D/Countly (124): Crash dump folder contains [1] files
D/Countly (124): Recording native crash dump: [30f6d9b8-b3b2-1553-2efe0ba2-36588990.dmp]
```

#### Pinned Certificate (Call this method before init)

##### Terminal

```
openssl s_client -connect try.count.ly:443 -showcerts
```

Run the above command and copy the content inside begin certificate and end certificate.

Example files are here:
[https://github.com/Countly/countly-sdk-react-native-bridge/blob/master/example/android.count.ly.cer](https://github.com/Countly/countly-sdk-react-native-bridge/blob/dev-nicolson/example/android.count.ly.cer)
[https://github.com/Countly/countly-sdk-react-native-bridge/blob/master/example/ios.count.ly.cer](https://github.com/Countly/countly-sdk-react-native-bridge/blob/dev-nicolson/example/ios.count.ly.cer)

Both files are different, android only needs the cert string, iOS needs the entire .cer file.

##### Android

```
cd AwesomeProject
ls
count.ly.cer
mkdir -p ./android/app/src/main/assets/
cp ./count.ly.cer ./android/app/src/main/assets/
```

##### iOS

```
open ./ios/AwesomeProject.xcworkspace
Right click on AwesomeProject and select `New Group` (ScreenShot 1)
Name it `Resources`
Drag and Drop count.ly.cer file under that folder (ScreenShot 2)
Make sure copy bundle resources has your certificate (Screenshot 4).
```

![Screenshot_Pinned_Certificate_2.png](https://support.countly.com/hc/article_attachments/23482524867353)

##### JS

```
Countly.pinnedCertificates("count.ly.cer");
```

Note: "count.ly.cer" is the name of the file. Replace this file with the one you have.
