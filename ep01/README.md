# EP01 — Prepare for Linux driver development

> **Earlier edition (archived).** The video linked below is unlisted. [Start the current course](../README.md#introduction--course-overview).

[English study guide](https://www.topeet.com/pages/linux-driver-development-01) · [Video](https://www.youtube.com/watch?v=f1dsmurabQY)

## Exercise 1: Choose a board with evidence

Fill in the worksheet below for each candidate board. Use the documentation for the exact board revision. Confirm current software support rather than assuming the versions in the lesson are current.

| Criterion | Evidence (document and revision) | Status (confirmed / missing / unknown) |
| --- | --- | --- |
| Source code and build instructions | | |
| Schematics and interface details | | |
| Debug, flashing and recovery instructions | | |
| Technical support and resources | | |
| Peripheral and compute needs | | |
| Budget and planned development scope | | |

Write three unresolved questions. Plan learning in this order: shell and host tools, file transfer and target access, building and deploying supplied examples, then driver development. This worksheet does not require hardware.

## Exercise 2: Host-only compiler preflight

Use a Linux host, a POSIX shell, and a host C compiler (`cc`). Run:

```sh
sh ep01/check-host.sh
```

The script reports whether `cc`, `make` and `ssh` are available, builds a small C program in a temporary directory and compares its output with the expected result. It does not install software, contact a network service, load a kernel module or touch a development board.

Expected output includes `Host C bit-mask check: PASS`. The program checks simple bit operations on an ordinary integer, not a device register. A successful check does not validate a cross-compiler or target BSP.

If `cc` is missing, follow your host distribution's installation instructions. If compilation fails, record the compiler error and verify the host compiler. If make or SSH is missing, use the appropriate host documentation before proceeding.

## Test scope

Host Linux only: the positive compile/run check and a deliberately missing compiler check were executed. No physical board was connected or tested. AI-assisted drafting; examples are original.
