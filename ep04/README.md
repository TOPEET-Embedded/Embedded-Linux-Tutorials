# EP04 — Write Your First Linux Driver in C

[English tutorial](https://www.topeet.com/pages/linux-driver-development-04) · [Video](https://www.youtube.com/watch?v=LhpeYA_E5AM)

The driver registers its initialization and exit callbacks with module_init and module_exit.

### helloworld.c

~~~c
#include <linux/module.h>
#include <linux/init.h>

static int helloworld_init(void)
{
    printk("helloworld!\n");
    return 0;
}

static void helloworld_exit(void)
{
    printk("helloworld bye\n");

}

module_init(helloworld_init);
module_exit(helloworld_exit);

MODULE_LICENSE("GPL");
MODULE_AUTHOR("fashi");
MODULE_VERSION("V1.0");
~~~

Host syntax check only, using GCC and stand-in kernel headers. No module build or board test.

Source: TOPEET Linux driver course, BV1vg411S7QW, Part 4. © 2026 Beijing TOPEET Electronics Co., Ltd. All rights reserved. Third-party trademarks and open-source materials remain subject to their respective owners and licenses.
