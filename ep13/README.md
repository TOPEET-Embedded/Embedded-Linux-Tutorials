# EP13 — How Kconfig, .config and Makefile Work Together

> **Earlier edition (archived).** The video linked below is unlisted. [Start the current course](../README.md#introduction--course-overview).

[Watch EP13 on YouTube](https://www.youtube.com/watch?v=AYEVQ699NXI) · [Official tutorial](https://www.topeet.com/pages/linux-driver-development-13) · [Episode index](../README.md)

If you save a new selection in `make menuconfig`, which file changes? In the kernel tree shown in this lesson, the answer is the hidden `.config` file at the top of the tree. The architecture's default configuration provides a starting point.

## Follow one choice through the build

| In the restaurant example | In the kernel tree | What it tells you |
| --- | --- | --- |
| Menu | `Kconfig` files | Which options are available |
| Order slip | `.config` | Which choices you saved |
| Recipe | `Makefile` rules | How the build uses those choices |

At [01:31](https://www.youtube.com/watch?v=AYEVQ699NXI&t=91s), the instructor contrasts `arch/arm/Kconfig` and `arch/arm64/Kconfig`. The target architecture determines which path applies. The proposed option A for `helloworld.c` is a thought experiment. The instructor does not add or compile that driver.

## Read-only exercise on the development host

At [03:16](https://www.youtube.com/watch?v=AYEVQ699NXI&t=196s), pause the RK3568 demonstration. From the top of a matching kernel source tree on your Linux host or VM, run these three checks. You can also follow along using the terminal shown in the video.

```sh
ls .config
ls
ls arch/arm64/configs/
```

1. Does the first command find `.config`? Plain `ls` normally hides names beginning with a dot, so its listing alone cannot answer this question.
2. Look for `rockchip_defconfig` in the last listing. Record whether the default file and the top-level `.config` each exist. A tree can contain a default file before anyone generates the active configuration.
3. Suppose you open the menu with an existing `.config`, select A, leave B unselected and save. Which file should you check next? Check the top-level `.config`. The menu starts from the existing choices and writes the updated choices when you save.

## What the terminal confirms

At [06:06](https://www.youtube.com/watch?v=AYEVQ699NXI&t=366s), the instructor removes the current configuration in the demonstration tree and runs `make rockchip_defconfig`. Watch for `configuration written to .config` and the subsequent `ls .config` check.

Keep this step video-only if you need your current settings. Regenerating the configuration can overwrite them. The demonstration confirms that the file was written. It does not show a byte-for-byte comparison, a completed kernel build or a board test.
