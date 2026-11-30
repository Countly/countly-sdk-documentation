---
title: "C++ (26.1) > Adding the SDK to the Project"
id: 29703740642716
url: https://support.countly.com/hc/en-us/articles/29703740642716-C-26-1
section: "SDK Archive"
edited_at: 2026-08-19T13:41:45Z
page: ../cpp-26-1.md
---

## Adding the SDK to the Project

Countly C++ SDK has been designed to work with very few dependencies in order to run on most platforms. To build this SDK, you need:

- C++ compiler with C++14 support
- libcurl (with openssl) and its headers if you are on *nix
- cmake >= 3.13

First, clone the repository with its submodules:

```bash
git clone --recursive https://github.com/Countly/countly-sdk-cpp
```

If submodules in your project are empty you can run this command at root of your project:

```bash
git submodule update --init --recursive
```

If you want to use SQLite to store session data persistently, build sqlite:

```bash
# assuming we are on project root
cd vendor/sqlite
cmake -D BUILD_SHARED_LIBS=ON -B build . # out of source build, we don't like clutter :)
# we define `BUILD_SHARED_LIBS` because sqlite's cmake file compiles statically by default for some reason
cd build
make # you might want to add something like -j8 to parallelize the build process
```

The cmake build flow is pretty straightforward:

```bash
# assuming we are on project root again
ccmake -B build . # this will launch a TUI, configure the build as you see fit
cd build
make
```

In case you would also need to install the built library, check for more information [here](../cpp-26-1.md#additional-project-install-option).

Build with the option `COUNTLY_BUILD_TESTS` and `COUNTLY_BUILD_SAMPLE`**ON** to build executables to run the tests and the sample app. Also set the `COUNTLY_USE_SQLITE`**ON** to use SQLite in your project.

```bash
cmake -DCOUNTLY_BUILD_SAMPLE=ON -DCOUNTLY_BUILD_TESTS=ON -DCOUNTLY_USE_SQLITE=ON -B build . # or do it interactively with cmake
cd build
make ./countly-tests   # run unit test
make ./countly-sample  # run sample app
```
