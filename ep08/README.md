# EP08 — ARCH and CROSS_COMPILE in the Kernel Makefile

[Official study guide](https://www.topeet.com/pages/linux-driver-development-08) · [Watch the lesson](https://www.youtube.com/watch?v=AiNka3uji4s)

Compare the two top-level kernel Makefiles shown in the lesson. In the 4412 example, the Makefile sets `ARCH` to `arm` and supplies an absolute cross-compiler prefix in `CROSS_COMPILE`. In the second example, `ARCH` refers to another variable and the compiler assignment has conditions. The instructor shows how to set `ARCH` to `arm64` and enter the absolute path to the appropriate compiler prefix for that example.

These notes describe the files shown in the lesson. This episode provides no standalone runnable exercise or board test result.
