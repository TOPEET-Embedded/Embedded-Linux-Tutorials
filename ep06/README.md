# EP06 — Read a Kernel Module Makefile

[English tutorial](https://www.topeet.com/pages/linux-driver-development-06) · [Video](https://www.youtube.com/watch?v=_NQlRCKkkmM)

Keep the Makefile and driver source in the same directory. The object name matches the source file stem.

### Makefile

Use the absolute path to your own kernel source tree in place of the example path.

~~~makefile
obj-m += helloworld.o
KDIR:=/home/topeet/linux-kernel
PWD?=$(shell pwd)
all:
	make -C $(KDIR) M=$(PWD) modules
clean:
	rm -f *.ko *.o *.mod.o *.mod.c *.symvers *.order
~~~

Host dry run only. `make -n all clean` printed the commands. No compilation, cleanup or board test was performed.

Source: TOPEET Linux driver course, BV1vg411S7QW, Part 6. © 2026 Beijing TOPEET Electronics Co., Ltd. All rights reserved. Third-party trademarks and open-source materials remain subject to their respective owners and licenses.
