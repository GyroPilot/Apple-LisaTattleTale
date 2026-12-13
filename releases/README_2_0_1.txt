Lisa TattleTale 2.0.1 (13 December 2026)    tool 419328      Tim O'Connor (bmwcyclist)

What the Lisa Office System tells a tool about your Lisa, page by page: the machine, its serial number and memory,
each disk by where it is connected, what is on each disk (tools with their numbers, documents and the tool that made
them), the devices and slot cards, parameter memory and the hardware settings, the ROMs themselves, and what an
ESPFuji ESProFile reports about itself and its Wi-Fi.

New in 2.0.1 (a fix; nothing else changed since 2.0):
- Page R's ROM helper has its own driver number now ('TTLR'). In 2.0 it used number 100, which other software
  may use too. The Lisa keeps one driver per number, so opening page R in 2.0 could take away another tool's
  driver (seen with the ESPFuji Driver test tool). 2.0.1 only ever removes its own helper.
- The helper file SYSTEM.CD_TTLROM is the same as in 2.0. A Lisa that already has it is not asked again.

New in 2.0:
- Page R reads the ROMs: the boot ROM's version and checksum word, all 16,384 bytes compared with the public dumps
  (B, C, D, F, H, 3A); the I/O board ROM's ID byte; each slot card's ROM, its version and the public dump it matches.
  To read them TattleTale puts a 1,536-byte read-only helper, SYSTEM.CD_TTLROM, on the start-up disk, and only after
  you press Y. Without it every other page works as before.
- W saves this Lisa's configuration as a text file on the tool's disk; F lists the saved ones (L shows one, X deletes
  one); K compares two, or one with this Lisa now (RETURN). Lines that change by themselves (clock, free space) are
  left out unless you press A.
- A scroll bar on long pages; questions shown as a black bar; the serial number on the Summary page.

Keys: S summary, V volumes, C what is on each disk, D devices, M memory, P settings, R ROMs, N network (ESPFuji),
T plain or technical view, W save, F saved ones, K compare, ? help, Q Save & Put Away. The same pages are in the
Look menu. A page longer than the window comes in parts: press its key again.

Install: copy Lisa TattleTale from this floppy to your hard disk on the Lisa desktop (Duplicate, then drag the
copy). For page N, put it on the ESProFile that runs ESPFuji (it talks to ESPFuji through the mailbox file there).

What it writes: the saved files (W) on its own disk, the helper (R, after Y) on the start-up disk, and request pages
into the ESPFuji mailbox file (N). Disks, their desktop catalogs and parameter memory are only read.

Tested on a Lisa 2/10 (10 Dec 2026, the 2.0.1 test build: page R read boot ROM H, I/O ROM ID $88 and the 2-port card's
ROM 1.00, the boot and card ROMs the same as the public dumps) and in LisaEm. The release differs from that test build
only in its version text. Source (MIT): github.com/GyroPilot/Apple-LisaTattleTale

As debuted and seen on David Greelish's ClassicComputingMedia channel, where Lisa TattleTale was first announced:
https://youtu.be/CVZXU_ZMdVE
