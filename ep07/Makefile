obj-m += helloworld.o
KDIR:=/home/topeet/work/linux_rk/rk356x_linux/kernel
PWD?=$(shell pwd)
all:
	make -C $(KDIR) M=$(PWD) modules
clean:
	rm -f *.ko *.o *.mod.o *.mod.c *.symvers *.order
