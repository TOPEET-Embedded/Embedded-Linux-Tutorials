# EP11 — How to Use make menuconfig

[Watch EP11 on YouTube](https://www.youtube.com/watch?v=6mi3vExu6fE) · [Official tutorial](https://www.topeet.com/pages/linux-driver-development-11) · [Course directory](https://www.topeet.com/pages/linux-driver-development-learn) · [Episode index](../README.md)

Why can one driver show an `M` while another only offers a check box? Look at the brackets around the selection. They tell you which choices the menu offers.

## Open the menu on the development host

1. [00:57](https://www.youtube.com/watch?v=6mi3vExu6fE&t=57s) — Set `ARCH` for the target board. The lesson uses `arm` and contrasts it with `arm64` for ARM64 and `mips` for the Loongson example shown.
2. [01:44](https://www.youtube.com/watch?v=6mi3vExu6fE&t=104s) — Run `make menuconfig` from the top of the Linux kernel source tree.

## If the menu does not open

[01:59 — Three examples from the lesson](https://www.youtube.com/watch?v=6mi3vExu6fE&t=119s)

| Symptom | What to check |
| --- | --- |
| Missing ncurses dependency | Install the missing ncurses dependency on the Ubuntu host. |
| Terminal window too small | Enlarge the window or switch to full screen. |
| No rule to make target `menuconfig` | In the example, the command ran in the wrong directory. Return to the top of the kernel source tree. |

## Read a driver option

[03:03](https://www.youtube.com/watch?v=6mi3vExu6fE&t=183s) — Move with the arrow keys. Press `/` to search, then type the term you want to find. [04:07](https://www.youtube.com/watch?v=6mi3vExu6fE&t=247s) — Press Space to cycle through the available states.

| Display in the lesson | Meaning |
| --- | --- |
| `[ ]` or `[*]` | Exclude the driver or build it into the kernel. These square brackets offer no module choice. |
| `< >`, `<M>` or `<*>` | Exclude the driver, build a separate module or build it into the kernel. |
| `( )` | A value field, such as a string or a hexadecimal number. The lesson gives the cross-compiler path as an example. |

**Reading check:** What changes when `<M>` becomes `<*>`? The driver moves from a separate module to a built-in selection. The menu records a configuration choice. This theory lesson reports no build or board test.
