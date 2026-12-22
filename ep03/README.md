# EP03 — A First Look at the Linux Kernel Source

This companion exercise supports **Linux Driver Development EP03**. It provides a read-only way to inspect the top-level layout of an extracted Linux kernel source tree.

- Video: https://www.youtube.com/watch?v=xt8NFVyO-_0
- Tutorial: https://www.topeet.com/pages/linux-driver-development-03
- Board used by the course: [iTOP-RK3568](https://www.topeet.com/products/itop-rk3568-sbc)

## What the exercise checks

`inspect_kernel_tree.py` looks for the major top-level directories introduced in the lesson, including `arch`, `Documentation`, `drivers`, `fs`, `include`, `kernel`, `mm`, `net`, `scripts`, and `tools`. It never changes the source tree.

## Run it

Python 3.9 or newer is sufficient.

```bash
python3 inspect_kernel_tree.py /path/to/extracted/linux-source
```

A complete match exits with status `0`. A missing expected directory exits with status `1` and lists what was not found. Kernel trees differ by release and vendor, so a missing directory is a prompt to investigate—not proof that the source package is invalid.

## Test it on the host

```bash
python3 -m unittest -v test_inspect_kernel_tree.py
```

The automated tests create temporary mock directory trees on the host. They verify the inspector logic only. They do **not** boot a kernel, build a vendor tree, or validate hardware on an RK3568 board.

## Expected result

For a tree containing all directories covered by the lesson, the final line should be:

```text
Missing: none
```

If directories are missing, compare the source package and kernel branch with the documentation supplied for your exact board and BSP.
