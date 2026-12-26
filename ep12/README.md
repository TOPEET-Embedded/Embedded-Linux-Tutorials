# EP12 — Hands-on make menuconfig for RK3568

[Watch EP12 on YouTube](https://www.youtube.com/watch?v=52iYwTLWYC8) · [Official tutorial](https://www.topeet.com/pages/linux-driver-development-12) · [Course directory](https://www.topeet.com/pages/linux-driver-development-learn) · [Episode index](../README.md)

The instructor runs the kernel configuration menu in an Ubuntu virtual machine. RK3568 is the target. The demonstration ends by discarding the changes, before any kernel build or board test.

## Open the ARM64 menu

Start at the top of the RK3568 Linux BSP used in the lesson. Its `kernel/` directory is the root of the kernel source tree.

```sh
cd kernel/
export ARCH=arm64
make menuconfig
```

Check the upper-left corner. The demonstration shows `Linux/arm64 4.19.206`. If the header shows `x86` instead, check the target architecture before continuing.

## Follow the menu demonstration

Use Up and Down to move the highlight. Left and Right select buttons along the bottom. Press `/`, type `led` and press Enter to search. Press Enter again to leave the results.

| Menu entry | Action and observation |
| --- | --- |
| Enable the block layer | Press Space twice. The square brackets change from `[*]` to `[ ]` and back to `[*]`. |
| Platform selection | Press Enter to open the submenu. Check the path on the left, then select Exit and press Enter to go up one level. |
| Boot options → Default kernel command string | Press Enter to inspect the value field marked by parentheses. The lesson supplies no replacement value. |
| Firmware Drivers → SCMI power domain driver | Watch the angle brackets as the instructor presses Space. The sequence is `<*>` → `< >` → `<M>` → `<*>` → `< >`. |

For the SCMI option, a star means built-in, a blank excludes the driver, and `M` selects a separate module.

## Exit without saving

The lesson explains the Save button and the prompt that appears on exit. To follow the demonstration, choose **No** at the prompt. The terminal shows the following message.

```text
Your configuration changes were NOT saved.
```
