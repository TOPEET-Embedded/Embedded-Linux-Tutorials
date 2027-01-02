# TOPEET Embedded Linux Driver Development

## Introduction / Course Overview

[Watch the introduction on YouTube](https://www.youtube.com/watch?v=dZ3wtPQ8-aA) · [Official playlist](https://www.youtube.com/playlist?list=PLRlhV8SeHHNM) · [English course directory](https://www.topeet.com/pages/linux-driver-development-learn)

Follow a request from an application to an LED to see how a Linux driver connects software and hardware. This introduction is separate from Episode 1. The course has 28 planned episodes.

<a name="ep01--can-you-learn-linux-drivers-without-microcontroller-experience"></a>

<a name="ep01--what-skills-do-you-need-to-learn-embedded-linux-drivers"></a>

## EP01 — Basic Requirements for Learning Linux Driver Development

[Watch EP01 on YouTube](https://youtu.be/kqr0ddnhxrw) · [EP01 course resources](https://www.topeet.com/pages/linux-driver-development-learn#current-ep01)

Laura and Roger explain how C and basic hardware knowledge help you get started, then compare the RK3568 and ULL boards in terms of budget and project needs.

- [00:00 Lesson overview, skills and study habits](https://youtu.be/kqr0ddnhxrw?t=0)
- [01:38 Choosing a development board](https://youtu.be/kqr0ddnhxrw?t=98)
- [04:00 Study plan](https://youtu.be/kqr0ddnhxrw?t=240)
- [04:57 RK3568 and ULL](https://youtu.be/kqr0ddnhxrw?t=297)

<a name="ep02--why-does-linux-need-device-drivers"></a>

## EP02 — What Is a Linux Device Driver?

[Watch EP02 on YouTube](https://youtu.be/oR8x3Y776bk) · [EP02 course resources](https://www.topeet.com/pages/linux-driver-development-learn#current-ep02)

Laura and Roger compare separate 8051 and STM32 bare-metal examples with Linux driver frameworks. They trace four software layers and explain how character, block and network devices differ. The iTOP-RK3568 Ethernet port illustrates how a network device sends and receives packets.

- [00:00 Lesson overview: The driver bridges software and hardware](https://youtu.be/oR8x3Y776bk?t=0)
- [00:17 Bare-metal examples](https://youtu.be/oR8x3Y776bk?t=17)
- [01:49 Linux driver frameworks](https://youtu.be/oR8x3Y776bk?t=109)
- [03:17 Three device groups](https://youtu.be/oR8x3Y776bk?t=197)

<a name="ep03--which-linux-kernel-source-should-i-use-for-my-board"></a>

## EP03 — Introduction to the Linux Kernel Source Code

[Watch EP03 on YouTube](https://youtu.be/8bMqBy1QpFQ) · [EP03 course resources](https://www.topeet.com/pages/linux-driver-development-learn#current-ep03)

Laura and Roger trace how chip vendors and board makers adapt upstream Linux kernel source. They explain how to find the source that matches your board and where to look for driver code. The animated directory listing uses linux-5.10.122 as a classroom example. The lesson shows no live commands or board tests.

- [00:00 Lesson overview and Linux Kernel Archives](https://youtu.be/8bMqBy1QpFQ?t=0)
- [00:26 Choose the board kernel](https://youtu.be/8bMqBy1QpFQ?t=26)
- [01:03 Kernel source tree](https://youtu.be/8bMqBy1QpFQ?t=63)
- [01:38 Explore key directories](https://youtu.be/8bMqBy1QpFQ?t=98)
- [03:28 Directory summary and recap](https://youtu.be/8bMqBy1QpFQ?t=208)

[Read-only directory exercise from the earlier edition](ep03/inspect_kernel_tree.py) checks the source tree layout only. It does not validate your BSP. Some kernel trees omit `firmware/`. Exit code `1` means at least one listed directory is missing and does not prove the package is faulty.

<a name="ep04--no-main-how-does-linux-know-what-to-call"></a>

## EP04 — Writing Your First Linux Driver: Hello World

[Watch EP04 on YouTube](https://youtu.be/rP27M3u2IYc) · [EP04 course resources](https://www.topeet.com/pages/linux-driver-development-learn#current-ep04)

In this illustrated editor walkthrough, we write `helloworld.c` and use `module_init` and `module_exit` to register our initialization and cleanup functions. We trace both callbacks and predict the two kernel log messages. We do not build, insert, remove or test the module on hardware here. Next, we compare built-in drivers with loadable modules in EP05. EP06 explains the Makefile before our RK3568 host-side build in EP07.

- [00:00 Lesson overview](https://youtu.be/rP27M3u2IYc?t=0)
- [00:10 Create the source file](https://youtu.be/rP27M3u2IYc?t=10)
- [00:34 Kernel headers](https://youtu.be/rP27M3u2IYc?t=34)
- [00:49 Editor diagnostics](https://youtu.be/rP27M3u2IYc?t=49)
- [01:11 Initialization callback](https://youtu.be/rP27M3u2IYc?t=71)
- [01:28 Return and printk](https://youtu.be/rP27M3u2IYc?t=88)
- [01:51 Registration](https://youtu.be/rP27M3u2IYc?t=111)
- [02:09 Cleanup callback](https://youtu.be/rP27M3u2IYc?t=129)
- [02:43 Module license](https://youtu.be/rP27M3u2IYc?t=163)
- [03:01 Optional metadata](https://youtu.be/rP27M3u2IYc?t=181)
- [03:20 Code review and quiz](https://youtu.be/rP27M3u2IYc?t=200)
- [04:19 Practice](https://youtu.be/rP27M3u2IYc?t=259)

<a name="ep05--do-you-have-to-reflash-the-entire-kernel"></a>

## EP05 — How to Compile Linux Drivers

[Watch EP05 on YouTube](https://youtu.be/chyZED31Xwc) · [EP05 course resources](https://www.topeet.com/pages/linux-driver-development-learn#current-ep05)

We use Hello World to compare building a driver into the kernel image with building it as a separate `.ko` file. A compatible module can be loaded when the kernel supports modules (`CONFIG_MODULES=y`). Unloading also requires kernel support and a module that is no longer in use. We explain these choices without rebuilding or flashing the kernel, loading a module or testing on hardware.

- [00:00 Lesson overview: Three development contexts](https://youtu.be/chyZED31Xwc?t=0)
- [00:21 Kernel source tree](https://youtu.be/chyZED31Xwc?t=21)
- [00:34 Built-in driver](https://youtu.be/chyZED31Xwc?t=34)
- [01:02 Loadable kernel module](https://youtu.be/chyZED31Xwc?t=62)
- [01:19 Image size and startup work](https://youtu.be/chyZED31Xwc?t=79)
- [01:56 Separate .ko file](https://youtu.be/chyZED31Xwc?t=116)
- [02:10 Load and unload conditions](https://youtu.be/chyZED31Xwc?t=130)
- [02:31 Quick check](https://youtu.be/chyZED31Xwc?t=151)
- [02:53 Recap and next lesson](https://youtu.be/chyZED31Xwc?t=173)

<a name="ep06--why-isnt-your-c-driver-a-kernel-module-yet"></a>

## EP06 — Compiling a Driver as a Kernel Module (Theory)

[Watch EP06 on YouTube](https://youtu.be/ZEiDFHTFuHc) · [EP06 course resources](https://www.topeet.com/pages/linux-driver-development-learn#current-ep06)

We read a reusable Makefile for an external kernel module. We trace how `obj-m` names the module target, how `KDIR` points to the prepared kernel tree and why a conditional assignment leaves an existing `PWD` unchanged. We walk through the build and clean recipes without running a build, loading a module or testing on a board.

- [00:00 Lesson overview: Why renaming cannot create a module](https://youtu.be/ZEiDFHTFuHc?t=0)
- [00:21 Read the reusable Makefile](https://youtu.be/ZEiDFHTFuHc?t=21)
- [00:47 The single-source build mechanism](https://youtu.be/ZEiDFHTFuHc?t=47)
- [01:04 obj-m and append assignment](https://youtu.be/ZEiDFHTFuHc?t=64)
- [01:29 KDIR and the prepared kernel tree](https://youtu.be/ZEiDFHTFuHc?t=89)
- [02:29 PWD is conditional](https://youtu.be/ZEiDFHTFuHc?t=149)
- [03:13 The build command in three pieces](https://youtu.be/ZEiDFHTFuHc?t=193)
- [04:43 Understand the clean recipe](https://youtu.be/ZEiDFHTFuHc?t=283)
- [05:16 Select build or clean](https://youtu.be/ZEiDFHTFuHc?t=316)
- [05:33 Final source and board change challenge](https://youtu.be/ZEiDFHTFuHc?t=333)
- [06:07 Next: RK3568 host-side build](https://youtu.be/ZEiDFHTFuHc?t=367)

<a name="ep07--how-to-build-a-kernel-module-for-rk3568"></a>

## EP07 — Cross-Compiling a Kernel Module for RK3568 (Hands-On)

[Watch EP07 on YouTube](https://youtu.be/pZWUA_51a0A) · [EP07 course resources](https://www.topeet.com/pages/linux-driver-development-learn#current-ep07) · [Course playlist](https://www.youtube.com/playlist?list=PLRlhV8SeHHNM)

We recreate our recorded Ubuntu 18.04 host session in English. We adapt the Makefile template to match `helloworld.c` with `obj-m += helloworld.o`. On our host, `KDIR` points to `/home/topeet/work/linux_rk/rk356x_linux/kernel`. Use the matching prepared kernel tree on your own system.

We use one terminal to locate the toolchain. In the driver terminal, we run `export ARCH=arm64` and set `CROSS_COMPILE` with `export` before running `make`. Exports in one terminal do not update another open shell. Follow `CC`, `MODPOST` and `LD` to `helloworld.ko`, then compare the output of `ls` after `make clean` and after rebuilding with `make`. We stop at the host build without loading the module on the board or running a new hardware test.

- [00:00 Lesson overview](https://youtu.be/pZWUA_51a0A?t=0)
- [00:16 Create and edit Makefile](https://youtu.be/pZWUA_51a0A?t=16)
- [01:26 Match module object and source](https://youtu.be/pZWUA_51a0A?t=86)
- [01:53 Find the real kernel build tree](https://youtu.be/pZWUA_51a0A?t=113)
- [02:44 Set architecture and toolchain](https://youtu.be/pZWUA_51a0A?t=164)
- [03:29 Which terminal gets export?](https://youtu.be/pZWUA_51a0A?t=209)
- [04:47 Build: -C and M, CC, MODPOST, LD](https://youtu.be/pZWUA_51a0A?t=287)
- [05:07 Check actual .ko output](https://youtu.be/pZWUA_51a0A?t=307)
- [05:22 Clean and rebuild](https://youtu.be/pZWUA_51a0A?t=322)
- [05:57 Five-step review](https://youtu.be/pZWUA_51a0A?t=357)

<a name="ep08--why-can-make-work-without-setting-arch-and-cross_compile"></a>

## EP08 — Kernel Module Compilation (Extended): ARCH & CROSS_COMPILE

[Watch EP08 on YouTube](https://youtu.be/sj61oSmvMBU) · [EP08 course resources](https://www.topeet.com/pages/linux-driver-development-learn#current-ep08)

In EP07 we exported `ARCH` and `CROSS_COMPILE`. When can we skip that step? In the kernel’s top-level Makefile, `?=` assigns a value only if the variable is undefined. An empty value still counts as defined.

The historical 4412 example supplies a default toolchain prefix for `arm`. The second example leaves the board model unspecified and selects a prefix according to whether `ARCH` is `arm` or `arm64`. For `arm64`, a wildcard check must find a matching toolchain directory before the corresponding conditional assignment can take effect. Check that the architecture matches your target and that the `CROSS_COMPILE` prefix identifies the tools you installed. We read the Makefiles without compiling or loading a module or testing on a board.

- [00:00 Kernel module compilation: kernel tree and Makefile](https://youtu.be/sj61oSmvMBU?t=0)
- [00:48 Conditional assignment and 4412 example](https://youtu.be/sj61oSmvMBU?t=48)
- [02:06 Architecture and toolchain branches](https://youtu.be/sj61oSmvMBU?t=126)
- [02:46 Choose suitable values](https://youtu.be/sj61oSmvMBU?t=166)
- [03:23 Quick check and recap](https://youtu.be/sj61oSmvMBU?t=203)

<a name="ep09--how-do-you-load-inspect-and-remove-linux-kernel-modules"></a>

## EP09 — Linux Kernel Module Loading Commands (Theory)

[Watch EP09 on YouTube](https://youtu.be/Of9ZR_acndE) · [EP09 course resources](https://www.topeet.com/pages/linux-driver-development-learn#current-ep09)

How can we tell whether a module is loaded? Building a `.ko` file only gives us a file. We use `lsmod` or read `/proc/modules` to check the running kernel. `modinfo` shows module metadata and cannot confirm that the module is loaded.

Suppose B depends on A. With `insmod`, we supply file paths and load A before B. For installed modules, `modprobe B` uses the module name and dependency information to load required modules. When unloading is supported and the modules are no longer in use, we remove B before A with `rmmod B` and then `rmmod A`. Both removal commands take module names.

We walk through these examples without running the commands, compiling or loading modules, or testing on a board.

- [00:00 Linux kernel module loading commands: essentials](https://youtu.be/Of9ZR_acndE?t=0)
- [00:24 insmod versus modprobe](https://youtu.be/Of9ZR_acndE?t=24)
- [01:14 Module dependencies](https://youtu.be/Of9ZR_acndE?t=74)
- [02:01 Installed-module syntax](https://youtu.be/Of9ZR_acndE?t=121)
- [02:19 Unload with rmmod](https://youtu.be/Of9ZR_acndE?t=139)
- [02:51 Check loading with lsmod](https://youtu.be/Of9ZR_acndE?t=171)
- [03:22 Read /proc/modules](https://youtu.be/Of9ZR_acndE?t=202)
- [03:37 Inspect metadata with modinfo](https://youtu.be/Of9ZR_acndE?t=217)
- [04:26 Review the command choices](https://youtu.be/Of9ZR_acndE?t=266)
- [04:48 Next: real module operations](https://youtu.be/Of9ZR_acndE?t=288)

<a name="ep10--how-do-you-know-your-linux-kernel-module-really-loaded"></a>

## EP10 — RK3568 Kernel Module Loading Lab

[Watch EP10 on YouTube](https://youtu.be/_66ZRzOF6fk) · [EP10 course resources](https://www.topeet.com/pages/linux-driver-development-learn#current-ep10)

**RK3568 board.** We follow the recorded Buildroot serial console with a known-safe teaching module built for the board’s running kernel and architecture. After `insmod helloworld.ko`, `lsmod` lists `helloworld` with size `16384` and a use count of `0`. A zero count does not mean the module is absent. We confirm its state is `Live` in `/proc/modules`.

The recorded board accepts `rmmod helloworld.ko`. We see `helloworld bye` and an empty module list. For reference, standard kmod uses the module name here, as in `rmmod helloworld`.

**Ubuntu host.** We inspect the compiled file with `modinfo`. It reports version `V1.0`, author `fashi`, license `GPL` and vermagic `4.19.206 SMP mod_unload aarch64`. These fields describe the file. Only the board’s runtime checks tell us whether the module is loaded there.

- [00:00 RK3568 Kernel Module Loading Lab](https://youtu.be/_66ZRzOF6fk?t=0)
- [00:15 Prepare an RK3568 lab](https://youtu.be/_66ZRzOF6fk?t=15)
- [00:36 Find and transfer the compiled module](https://youtu.be/_66ZRzOF6fk?t=36)
- [00:59 Recognize the board serial prompt](https://youtu.be/_66ZRzOF6fk?t=59)
- [01:16 Insert the kernel module](https://youtu.be/_66ZRzOF6fk?t=76)
- [01:36 Follow module_init and printk](https://youtu.be/_66ZRzOF6fk?t=96)
- [01:59 Verify with lsmod](https://youtu.be/_66ZRzOF6fk?t=119)
- [02:16 Read /proc/modules](https://youtu.be/_66ZRzOF6fk?t=136)
- [02:36 Predict removal](https://youtu.be/_66ZRzOF6fk?t=156)
- [02:55 Follow module_exit](https://youtu.be/_66ZRzOF6fk?t=175)
- [03:12 Verify removal](https://youtu.be/_66ZRzOF6fk?t=192)
- [03:26 Inspect metadata on the Ubuntu host](https://youtu.be/_66ZRzOF6fk?t=206)
- [03:45 Read module information](https://youtu.be/_66ZRzOF6fk?t=225)
- [04:07 Match the running kernel](https://youtu.be/_66ZRzOF6fk?t=247)
- [04:26 Practice checklist](https://youtu.be/_66ZRzOF6fk?t=266)

## EP11 — Built-in or Module? How to Read make menuconfig

[Watch EP11 on YouTube](https://youtu.be/elIFGvmAyUQ) · [EP11 course resources](https://www.topeet.com/pages/linux-driver-development-learn#current-ep11)

We choose the target `ARCH`, check the kernel source root and walk through three reasons the menu might not open. Moving the highlight leaves the setting unchanged. Press Space to cycle through available states or Enter to edit a value.

In our driver example, `<M>` selects a separate module, `<*>` selects a built-in driver and `< >` leaves it out. The module option requires module support and compatible dependencies. We use illustrated menus only. We do not build a kernel, load a driver or test a board in this lesson.

- [00:00 Built-in or module?](https://youtu.be/elIFGvmAyUQ?t=0)
- [00:20 The menu](https://youtu.be/elIFGvmAyUQ?t=20)
- [00:36 Target ARCH](https://youtu.be/elIFGvmAyUQ?t=36)
- [01:07 Source root](https://youtu.be/elIFGvmAyUQ?t=67)
- [01:18 Three errors](https://youtu.be/elIFGvmAyUQ?t=78)
- [02:07 Navigation](https://youtu.be/elIFGvmAyUQ?t=127)
- [02:32 State marks](https://youtu.be/elIFGvmAyUQ?t=152)
- [02:57 Brackets](https://youtu.be/elIFGvmAyUQ?t=177)
- [03:51 Value entries](https://youtu.be/elIFGvmAyUQ?t=231)
- [04:03 Recap](https://youtu.be/elIFGvmAyUQ?t=243)

## EP12 — Will My Changes Stick? menuconfig on RK3568

[Watch EP12 on YouTube](https://youtu.be/6qQXO2MUTBo) · [EP12 course resources](https://www.topeet.com/pages/linux-driver-development-learn#current-ep12)

On an Ubuntu host, we locate the RK3568 kernel source, set `ARCH=arm64` and open `menuconfig`. We search for `led`, compare Boolean and tristate options and follow the SCMI example. The lesson combines recorded host commands with illustrated menus.

We highlight **Save** without activating it, then choose **No** on exit. The terminal confirms that the configuration changes were **not saved**. We do not build the kernel or test it on the board.

- [00:00 Will my changes stick?](https://youtu.be/6qQXO2MUTBo?t=0)
- [00:12 Kernel source and target](https://youtu.be/6qQXO2MUTBo?t=12)
- [00:47 ARCH and menuconfig](https://youtu.be/6qQXO2MUTBo?t=47)
- [01:36 Menu navigation](https://youtu.be/6qQXO2MUTBo?t=96)
- [01:53 Search for led](https://youtu.be/6qQXO2MUTBo?t=113)
- [02:19 Boolean options](https://youtu.be/6qQXO2MUTBo?t=139)
- [02:58 Submenus and input fields](https://youtu.be/6qQXO2MUTBo?t=178)
- [03:38 SCMI tristate cycle](https://youtu.be/6qQXO2MUTBo?t=218)
- [04:21 Save or exit without saving](https://youtu.be/6qQXO2MUTBo?t=261)
- [04:59 Review and practice](https://youtu.be/6qQXO2MUTBo?t=299)

## Earlier edition (archived)

Episodes 1–13 of the earlier edition are unlisted. The study guides, exercises and direct video links below remain available for reference.

| Episode | Study guide | Exercise or notes |
| --- | --- | --- |
| 01 — What to Learn First and How to Choose a Board | [Official tutorial](https://www.topeet.com/pages/linux-driver-development-01) | [Preparation worksheet and host-only checks](ep01/README.md) |
| 02 — What Is a Linux Device Driver? | [Official tutorial](https://www.topeet.com/pages/linux-driver-development-02) | [Read-only interface inspection and unit tests](ep02/README.md) |
| 03 — A First Look at the Linux Kernel Source | [Official tutorial](https://www.topeet.com/pages/linux-driver-development-03) | [Read-only source-tree inspection and unit tests](ep03/README.md) |
| 04 — Write Your First Linux Driver in C | [Official tutorial](https://www.topeet.com/pages/linux-driver-development-04) | [Hello World source](ep04/README.md) |
| 05 — Two Ways to Build a Linux Driver | [Official tutorial](https://www.topeet.com/pages/linux-driver-development-05) | [Build approaches](ep05/README.md) |
| 06 — Read a Kernel Module Makefile | [Official tutorial](https://www.topeet.com/pages/linux-driver-development-06) | [Makefile example](ep06/README.md) |
| 07 — Compile a Kernel Module for RK3568 | [Official tutorial](https://www.topeet.com/pages/linux-driver-development-07) | [RK3568 module build](ep07/README.md) |
| 08 — ARCH and CROSS_COMPILE in the Kernel Makefile | [Official tutorial](https://www.topeet.com/pages/linux-driver-development-08) | [Makefile notes](ep08/README.md) |
| 09 — Loading and Unloading Linux Kernel Modules | [Official tutorial](https://www.topeet.com/pages/linux-driver-development-09) | [Module command notes](ep09/README.md) |
| 11 — How to Use make menuconfig | [Official tutorial](https://www.topeet.com/pages/linux-driver-development-11) | [menuconfig notes](ep11/README.md) |
| 12 — Hands-on make menuconfig for RK3568 | [Official tutorial](https://www.topeet.com/pages/linux-driver-development-12) | [RK3568 walkthrough](ep12/README.md) |
| 13 — How Kconfig, .config and Makefile Work Together | [Official tutorial](https://www.topeet.com/pages/linux-driver-development-13) | [Configuration file exercise](ep13/README.md) |

[Course directory](https://www.topeet.com/pages/linux-driver-development-learn) · [EP01 video](https://www.youtube.com/watch?v=f1dsmurabQY) · [EP02 video](https://www.youtube.com/watch?v=EBbZxiOITdI) · [EP03 video](https://www.youtube.com/watch?v=xt8NFVyO-_0) · [EP04 video](https://www.youtube.com/watch?v=LhpeYA_E5AM) · [EP05 video](https://www.youtube.com/watch?v=UXzVs1nssK0) · [EP06 video](https://www.youtube.com/watch?v=_NQlRCKkkmM) · [EP07 video](https://www.youtube.com/watch?v=t8sgzczZjVw) · [EP08 video](https://www.youtube.com/watch?v=AiNka3uji4s) · [EP09 video](https://www.youtube.com/watch?v=m9JCm0WF51s) · [EP11 video](https://www.youtube.com/watch?v=6mi3vExu6fE) · [EP12 video](https://www.youtube.com/watch?v=52iYwTLWYC8) · [EP13 video](https://www.youtube.com/watch?v=AYEVQ699NXI)

The EP01–03 exercises are original supplementary practice, not vendor SDK files. Each exercise explains its test scope. No hardware validation is implied.
