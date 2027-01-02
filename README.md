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

## EP03 — Which Linux Kernel Source Should I Use for My Board?

[Watch EP03 on YouTube](https://youtu.be/WNLuKliIWzU) · [EP03 course resources](https://www.topeet.com/pages/linux-driver-development-learn#current-ep03)

Laura and Roger trace how chip vendors and board makers adapt upstream Linux kernel source. They explain how to find the source that matches your board and where to look for driver code. The animated directory listing uses linux-5.10.122 as a classroom example. The lesson shows no live commands or board tests.

- [00:00 Choosing the right kernel source](https://youtu.be/WNLuKliIWzU?t=0)
- [00:30 From chip vendor to board](https://youtu.be/WNLuKliIWzU?t=30)
- [01:07 Reading the source tree](https://youtu.be/WNLuKliIWzU?t=67)
- [01:42 A tour of 20 directories](https://youtu.be/WNLuKliIWzU?t=102)
- [03:32 Checking your board’s source](https://youtu.be/WNLuKliIWzU?t=212)

[Read-only directory exercise from the earlier edition](ep03/inspect_kernel_tree.py) checks the source tree layout only. It does not validate your BSP. Some kernel trees omit `firmware/`. Exit code `1` means at least one listed directory is missing and does not prove the package is faulty.

## EP04 — No main()? How Does Linux Know What to Call?

[Watch EP04 on YouTube](https://youtu.be/Dshcs1igmMg) · [EP04 course resources](https://www.topeet.com/pages/linux-driver-development-learn#current-ep04)

In this illustrated editor walkthrough, we write `helloworld.c` and use `module_init` and `module_exit` to register our initialization and cleanup functions. We trace both callbacks and predict the two kernel log messages. We do not build, insert, remove or test the module on hardware here. Next, we compare built-in drivers with loadable modules in EP05. EP06 explains the Makefile before our RK3568 host-side build in EP07.

- [00:00 Write helloworld.c and trace both messages](https://youtu.be/Dshcs1igmMg?t=0)
- [00:11 Create the folder and helloworld.c](https://youtu.be/Dshcs1igmMg?t=11)
- [00:35 Include the headers and check the editor warning](https://youtu.be/Dshcs1igmMg?t=35)
- [01:12 Write the initialization function](https://youtu.be/Dshcs1igmMg?t=72)
- [01:29 Return zero and use printk](https://youtu.be/Dshcs1igmMg?t=89)
- [01:52 Match module_init to its function](https://youtu.be/Dshcs1igmMg?t=112)
- [02:10 Write and register the cleanup function](https://youtu.be/Dshcs1igmMg?t=130)
- [02:44 License, parameters and optional metadata](https://youtu.be/Dshcs1igmMg?t=164)
- [03:21 Read the full code and check your understanding](https://youtu.be/Dshcs1igmMg?t=201)
- [04:05 Trace both callbacks](https://youtu.be/Dshcs1igmMg?t=245)
- [04:20 Try it yourself](https://youtu.be/Dshcs1igmMg?t=260)

## EP05 — Do You Have to Reflash the Entire Kernel?

[Watch EP05 on YouTube](https://youtu.be/UflfgYHYSgo) · [EP05 course resources](https://www.topeet.com/pages/linux-driver-development-learn#current-ep05)

We use Hello World to compare building a driver into the kernel image with building it as a separate `.ko` file. A compatible module can be loaded when the kernel supports modules (`CONFIG_MODULES=y`). Unloading also requires kernel support and a module that is no longer in use. We explain these choices without rebuilding or flashing the kernel, loading a module or testing on hardware.

- [00:00 Choose the build path](https://youtu.be/UflfgYHYSgo?t=0)
- [00:10 Three development contexts](https://youtu.be/UflfgYHYSgo?t=10)
- [00:23 Kernel source tree](https://youtu.be/UflfgYHYSgo?t=23)
- [00:36 Built-in driver](https://youtu.be/UflfgYHYSgo?t=36)
- [01:04 Loadable kernel module](https://youtu.be/UflfgYHYSgo?t=64)
- [01:21 Image size and startup work](https://youtu.be/UflfgYHYSgo?t=81)
- [01:58 Separate .ko file](https://youtu.be/UflfgYHYSgo?t=118)
- [02:12 Load and unload conditions](https://youtu.be/UflfgYHYSgo?t=132)
- [02:33 Quick check](https://youtu.be/UflfgYHYSgo?t=153)
- [02:55 Recap and next lesson](https://youtu.be/UflfgYHYSgo?t=175)

## EP06 — Why Isn't Your C Driver a Kernel Module Yet?

[Watch EP06 on YouTube](https://youtu.be/J_4utTidwfk) · [EP06 course resources](https://www.topeet.com/pages/linux-driver-development-learn#current-ep06)

We read a reusable Makefile for an external kernel module. We trace how `obj-m` names the module target, how `KDIR` points to the prepared kernel tree and why a conditional assignment leaves an existing `PWD` unchanged. We walk through the build and clean recipes without running a build, loading a module or testing on a board.

- [00:00 Why isn’t it a kernel module yet?](https://youtu.be/J_4utTidwfk?t=0)
- [00:26 Read the reusable Makefile](https://youtu.be/J_4utTidwfk?t=26)
- [00:52 The single-source build mechanism](https://youtu.be/J_4utTidwfk?t=52)
- [01:09 obj-m and append assignment](https://youtu.be/J_4utTidwfk?t=69)
- [01:34 KDIR and the prepared kernel tree](https://youtu.be/J_4utTidwfk?t=94)
- [02:34 PWD is conditional](https://youtu.be/J_4utTidwfk?t=154)
- [03:18 The build command in three pieces](https://youtu.be/J_4utTidwfk?t=198)
- [04:48 Understand the clean recipe](https://youtu.be/J_4utTidwfk?t=288)
- [05:21 Select build or clean](https://youtu.be/J_4utTidwfk?t=321)
- [05:38 Final source and board change challenge](https://youtu.be/J_4utTidwfk?t=338)
- [06:12 Next: RK3568 host-side build](https://youtu.be/J_4utTidwfk?t=372)

## EP07 — How to Build a Kernel Module for RK3568

[Watch EP07 on YouTube](https://youtu.be/o11Aq-nw5Lk) · [EP07 course resources](https://www.topeet.com/pages/linux-driver-development-learn#current-ep07) · [Course playlist](https://www.youtube.com/playlist?list=PLRlhV8SeHHNM)

We recreate our recorded Ubuntu 18.04 host session in English. We adapt the Makefile template to match `helloworld.c` with `obj-m += helloworld.o`. On our host, `KDIR` points to `/home/topeet/work/linux_rk/rk356x_linux/kernel`. Use the matching prepared kernel tree on your own system.

We use one terminal to locate the toolchain. In the driver terminal, we run `export ARCH=arm64` and set `CROSS_COMPILE` with `export` before running `make`. Exports in one terminal do not update another open shell. Follow `CC`, `MODPOST` and `LD` to `helloworld.ko`, then compare the output of `ls` after `make clean` and after rebuilding with `make`. We stop at the host build without loading the module on the board or running a new hardware test.

- [00:00 Can we build a real kernel module?](https://youtu.be/o11Aq-nw5Lk?t=0)
- [00:29 Create and edit Makefile](https://youtu.be/o11Aq-nw5Lk?t=29)
- [01:40 Match module object and source](https://youtu.be/o11Aq-nw5Lk?t=100)
- [02:07 Find the real kernel build tree](https://youtu.be/o11Aq-nw5Lk?t=127)
- [02:58 Set architecture and toolchain](https://youtu.be/o11Aq-nw5Lk?t=178)
- [03:43 Which terminal gets export?](https://youtu.be/o11Aq-nw5Lk?t=223)
- [05:01 Build: -C and M, CC, MODPOST, LD](https://youtu.be/o11Aq-nw5Lk?t=301)
- [05:21 Check the actual .ko output](https://youtu.be/o11Aq-nw5Lk?t=321)
- [05:36 Clean and rebuild](https://youtu.be/o11Aq-nw5Lk?t=336)
- [06:11 Five-step review](https://youtu.be/o11Aq-nw5Lk?t=371)

## EP08 — Why Can make Work Without Setting ARCH and CROSS_COMPILE?

[Watch EP08 on YouTube](https://youtu.be/92NW_Y2o6sg) · [EP08 course resources](https://www.topeet.com/pages/linux-driver-development-learn#current-ep08)

In EP07 we exported `ARCH` and `CROSS_COMPILE`. When can we skip that step? In the kernel’s top-level Makefile, `?=` assigns a value only if the variable is undefined. An empty value still counts as defined.

The historical 4412 example supplies a default toolchain prefix for `arm`. The second example leaves the board model unspecified and selects a prefix according to whether `ARCH` is `arm` or `arm64`. For `arm64`, a wildcard check must find a matching toolchain directory before the corresponding conditional assignment can take effect. Check that the architecture matches your target and that the `CROSS_COMPILE` prefix identifies the tools you installed. We read the Makefiles without compiling or loading a module or testing on a board.

- [00:00 Why make can work](https://youtu.be/92NW_Y2o6sg?t=0)
- [00:35 Kernel tree and top-level Makefile](https://youtu.be/92NW_Y2o6sg?t=35)
- [01:14 Conditional assignment and 4412 example](https://youtu.be/92NW_Y2o6sg?t=74)
- [02:32 Architecture and toolchain branches](https://youtu.be/92NW_Y2o6sg?t=152)
- [03:12 Choose suitable values](https://youtu.be/92NW_Y2o6sg?t=192)
- [03:49 Quick check and recap](https://youtu.be/92NW_Y2o6sg?t=229)

## EP09 — How Do You Load, Inspect and Remove Linux Kernel Modules?

[Watch EP09 on YouTube](https://youtu.be/TkvDl7rcVvM) · [EP09 course resources](https://www.topeet.com/pages/linux-driver-development-learn#current-ep09)

How can we tell whether a module is loaded? Building a `.ko` file only gives us a file. We use `lsmod` or read `/proc/modules` to check the running kernel. `modinfo` shows module metadata and cannot confirm that the module is loaded.

Suppose B depends on A. With `insmod`, we supply file paths and load A before B. For installed modules, `modprobe B` uses the module name and dependency information to load required modules. When unloading is supported and the modules are no longer in use, we remove B before A with `rmmod B` and then `rmmod A`. Both removal commands take module names.

We walk through these examples without running the commands, compiling or loading modules, or testing on a board.

- [00:00 Built does not mean loaded](https://youtu.be/TkvDl7rcVvM?t=0)
- [00:17 Loadable module essentials](https://youtu.be/TkvDl7rcVvM?t=17)
- [00:32 insmod versus modprobe](https://youtu.be/TkvDl7rcVvM?t=32)
- [01:22 Module dependencies](https://youtu.be/TkvDl7rcVvM?t=82)
- [02:09 Installed-module syntax](https://youtu.be/TkvDl7rcVvM?t=129)
- [02:27 Unload with rmmod](https://youtu.be/TkvDl7rcVvM?t=147)
- [02:59 Check loading with lsmod](https://youtu.be/TkvDl7rcVvM?t=179)
- [03:30 Read /proc/modules](https://youtu.be/TkvDl7rcVvM?t=210)
- [03:45 Inspect metadata with modinfo](https://youtu.be/TkvDl7rcVvM?t=225)
- [04:34 Review the command choices](https://youtu.be/TkvDl7rcVvM?t=274)
- [04:56 Next: real module operations](https://youtu.be/TkvDl7rcVvM?t=296)

## EP10 — How Do You Know Your Linux Kernel Module Really Loaded?

[Watch EP10 on YouTube](https://youtu.be/sRD4VRU4uNo) · [EP10 course resources](https://www.topeet.com/pages/linux-driver-development-learn#current-ep10)

**RK3568 board.** We follow the recorded Buildroot serial console with a known-safe teaching module built for the board’s running kernel and architecture. After `insmod helloworld.ko`, `lsmod` lists `helloworld` with size `16384` and a use count of `0`. A zero count does not mean the module is absent. We confirm its state is `Live` in `/proc/modules`.

The recorded board accepts `rmmod helloworld.ko`. We see `helloworld bye` and an empty module list. For reference, standard kmod uses the module name here, as in `rmmod helloworld`.

**Ubuntu host.** We inspect the compiled file with `modinfo`. It reports version `V1.0`, author `fashi`, license `GPL` and vermagic `4.19.206 SMP mod_unload aarch64`. These fields describe the file. Only the board’s runtime checks tell us whether the module is loaded there.

- [00:00 Three clues of real loading](https://youtu.be/sRD4VRU4uNo?t=0)
- [00:18 Prepare an RK3568 lab](https://youtu.be/sRD4VRU4uNo?t=18)
- [00:39 Find and transfer the compiled module](https://youtu.be/sRD4VRU4uNo?t=39)
- [01:02 Recognize the board serial prompt](https://youtu.be/sRD4VRU4uNo?t=62)
- [01:19 Insert the kernel module](https://youtu.be/sRD4VRU4uNo?t=79)
- [01:39 Follow module_init and printk](https://youtu.be/sRD4VRU4uNo?t=99)
- [02:02 Verify with lsmod](https://youtu.be/sRD4VRU4uNo?t=122)
- [02:19 Read /proc/modules](https://youtu.be/sRD4VRU4uNo?t=139)
- [02:39 Predict removal](https://youtu.be/sRD4VRU4uNo?t=159)
- [02:58 Follow module_exit](https://youtu.be/sRD4VRU4uNo?t=178)
- [03:14 Verify removal](https://youtu.be/sRD4VRU4uNo?t=194)
- [03:29 Inspect metadata on the Ubuntu host](https://youtu.be/sRD4VRU4uNo?t=209)
- [03:48 Read module information](https://youtu.be/sRD4VRU4uNo?t=228)
- [04:09 Match the running kernel](https://youtu.be/sRD4VRU4uNo?t=249)
- [04:29 Practice checklist](https://youtu.be/sRD4VRU4uNo?t=269)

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
