---
title: "C++ > Adding the SDK to the Project"
id: 4416163384857
url: https://support.countly.com/hc/en-us/articles/4416163384857-C
section: "SDK Specs"
edited_at: 2026-11-30T13:15:46Z
page: ../cpp.md
---

## Adding the SDK to the Project

Countly C++ SDK has been designed to work with very few dependencies in order to run on most platforms. To build this SDK, you need:

- C++ compiler with C++14 support
- CMake 3.13 or newer
- OpenSSL and its headers (not needed when building with `COUNTLY_USE_CUSTOM_SHA256`)
- libcurl and its headers on Linux and macOS (not needed when building with `COUNTLY_USE_CUSTOM_HTTP`). On Windows, the SDK uses the system's WinHTTP.

First, clone the repository with its submodules:

```bash
git clone --recursive https://github.com/Countly/countly-sdk-cpp
```

If submodules in your project are empty you can run this command at root of your project:

```bash
git submodule update --init --recursive
```

If you want to use SQLite to store session data persistently, no separate build step is needed anymore: the SDK bundles the official SQLite amalgamation (currently 3.53.4) and compiles it into the library automatically when the `COUNTLY_USE_SQLITE` option is enabled. This also works on Windows.

> [!NOTE]
> Upgrading from an SDK version before 26.8.0? The old `vendor/sqlite` submodule was removed. After pulling, run `git submodule deinit -f vendor/sqlite` once in existing clones. Existing database files remain fully compatible.

The cmake build flow is pretty straightforward:

```bash
# assuming we are on project root again
ccmake -B build . # this will launch a TUI, configure the build as you see fit
cd build
make
```

In case you would also need to install the built library, check for more information [here](../cpp.md#installing-the-sdk-on-the-system).

Build with the options `COUNTLY_BUILD_TESTS` and `COUNTLY_BUILD_SAMPLE` **ON** to build executables to run the tests and the sample app. Also set `COUNTLY_USE_SQLITE` **ON** to use SQLite in your project.

When `COUNTLY_USE_SQLITE` is **ON**, the bundled SQLite amalgamation is compiled into the library by default. If you prefer linking the platform's SQLite instead (for example, to keep binaries smaller when a system SQLite is already present), additionally set `COUNTLY_USE_SYSTEM_SQLITE` **ON**. This requires the SQLite development files (e.g. `libsqlite3-dev`) and CMake 3.14 or newer.

```bash
cmake -DCOUNTLY_BUILD_SAMPLE=ON -DCOUNTLY_BUILD_TESTS=ON -DCOUNTLY_USE_SQLITE=ON -B build . # or do it interactively with ccmake
cd build
make
./countly-tests   # run unit tests
./countly-sample  # run sample app
```

The SDK also bundles nlohmann/json, which is part of its public API. If your application already uses nlohmann/json, set `COUNTLY_USE_SYSTEM_JSON` **ON** so that the SDK is built against your copy (version 3.11 or newer, found with CMake's `find_package`) and both use the same version. If the SDK headers find a nlohmann/json older than 3.11 first on the include path, the build stops with an error that explains this.

To use the SDK from your own CMake project, add the SDK folder as a subdirectory and link the `countly::countly` target:

```text
add_subdirectory(countly-sdk-cpp)
target_link_libraries(your_app PRIVATE countly::countly)
```

The SDK can be built as a shared library (the default) or as a static library, by setting `BUILD_SHARED_LIBS` **OFF**.
