# EP07 — Compile a Kernel Module for RK3568

[English tutorial](https://www.topeet.com/pages/linux-driver-development-07) · [Video](https://www.youtube.com/watch?v=t8sgzczZjVw)

Use a successfully built RK3568 kernel tree and the Linaro toolchain from the BSP. The lesson demonstrates the resulting helloworld.ko file.

### Makefile

Use the absolute path to your own kernel source tree in place of the example path.

~~~makefile
obj-m += helloworld.o
KDIR:=/home/topeet/work/linux_rk/rk356x_linux/kernel
PWD?=$(shell pwd)
all:
	make -C $(KDIR) M=$(PWD) modules
clean:
	rm -f *.ko *.o *.mod.o *.mod.c *.symvers *.order
~~~

Host dry run only. `make -n all clean` printed the commands. No compilation, cleanup or board test was performed.

Source: TOPEET Linux driver course, BV1vg411S7QW, Part 7. © 2026 Beijing TOPEET Electronics Co., Ltd. All rights reserved. Third-party trademarks and open-source materials remain subject to their respective owners and licenses.
