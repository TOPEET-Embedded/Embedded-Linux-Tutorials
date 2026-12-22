# EP02 — What is a Linux device driver?

An original, read-only companion exercise for the released TOPEET Linux Device Driver Development lesson (December 22, 2026).

- [Official tutorial and chapters](https://www.topeet.com/pages/linux-driver-development-02)
- [Video](https://www.youtube.com/watch?v=EBbZxiOITdI)
- [Previous lesson](https://www.topeet.com/pages/linux-driver-development-01)
- [Course directory](https://www.topeet.com/pages/linux-driver-development-learn)

## Exercise: observe device interfaces without writing to hardware

On a Linux host with Python 3, run from this directory:

```sh
python3 -m unittest -v
python3 inspect_interfaces.py
```

Record whether /dev/null is a character device; list block-device names, network interfaces, and input-device names if visible. Explain why a network interface is not necessarily an entry in /dev.

Expected: /dev/null is normally a character device. Your list of block devices, network interfaces and input nodes will vary. A container or a restricted system may expose an empty list or report an unavailable directory. Neither result proves a device is defective.

This exercise is read-only: it does not open a hardware device, write any registers, load drivers or change networking. Three tests passed on a Linux host (the host /dev/null check and simulated directory fixtures); no physical RK3568 board or MCU was tested. Do not run it with elevated privileges just to fill in unavailable results.

If Python 3 is unavailable, use your distribution's documented installation procedure. If sysfs is restricted, try a normal Linux host, or use the tests to see a small simulated directory tree.

The 8051 and STM32 examples in the lesson illustrate the bare-metal approach; this exercise does not reproduce or validate their register configurations.

## Copyright

See the [official tutorial's Copyright & Usage Notice](https://www.topeet.com/pages/linux-driver-development-02) for the production's copyright and synthetic-narration attribution. Third-party and open-source materials remain subject to their applicable licenses.
