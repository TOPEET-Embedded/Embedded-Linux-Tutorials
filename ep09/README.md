# EP09 — Loading and Unloading Linux Kernel Modules

[Watch EP09 on YouTube (5:31)](https://www.youtube.com/watch?v=m9JCm0WF51s) · [Official study guide](https://www.topeet.com/pages/linux-driver-development-09) · [Course index](../README.md)

A compiled module such as `hello_world.ko` is a file. How do you tell whether the kernel has loaded it? The lesson separates three questions.

## What needs to load first?

The instructor draws two modules. Module `b.ko` depends on `a.ko`.

- With `insmod`, loading `b.ko` directly fails in this example because `a.ko` is missing from the running kernel. The dependency must load first.
- With `modprobe`, the loader can resolve the dependency and load `a.ko` before `b.ko`.

## Which modules are loaded?

Use `lsmod` or read `/proc/modules` to see the current list. The lesson introduces `rmmod` to remove a loaded module. To check the effect of removal, look for the module name in the list again.

## What does the module declare?

`modinfo` shows module details, including the author and license when the module declares them. To check whether the module is currently loaded, use the loaded-module list.

This lesson covers the concepts through diagrams. It includes no terminal session or board test.
