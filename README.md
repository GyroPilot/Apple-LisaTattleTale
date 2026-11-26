# Lisa TattleTale

A system information tool for the Apple Lisa Office System, in the spirit of TattleTech: what the Office System
tells a tool about the Lisa it runs on. The machine and its memory, each disk by where it is connected (built-in
hard disk, floppy, a slot card's port), what is on each disk, the devices and slot cards, parameter memory and the
hardware settings, what the boot ROM tests, and what an ESPFuji ESProFile reports about itself and its Wi-Fi.

**As debuted and seen on David Greelish's ClassicComputingMedia channel**, where Lisa TattleTale was first
announced (YouTube, 25 November 2026): [watch the interview](https://youtu.be/CVZXU_ZMdVE); TattleTale
[starts at 35:50](https://youtu.be/CVZXU_ZMdVE?t=2150).

Tool number **419328** in the GyroPilot series. Lisa Pascal, Workshop 3.0, Lisa Office System 3.1.

## Two views

Every page has a **plain view** (the default: framed boxes in plain words) and a **technical view** (key **T**:
the OS call behind each value, device numbers, IDs and ecodes). A page longer than the window comes in parts:
press its key again for the next part; the "Its key again: next part." line blinks while more parts follow.

## Keys (also in the Look menu)

| Key | Page |
|---|---|
| S | summary: machine, disks, slots and devices, clock |
| V | volumes: each disk device, its volume, used and free space |
| C | what is on each disk: tools with their numbers, documents and the tool that made them, folders; C again after the last part shows the next disk |
| D | devices the OS lists, and the slot cards by name |
| M | memory: total, this tool's process, its data segments |
| P | settings: parameter memory (read only) and the hardware library |
| R | what the boot ROM tests, and what a tool can and cannot see of it |
| N | network: the ESPFuji on this tool's ESProFile (firmware, Wi-Fi, clocks, activity) |
| T | plain or technical view |
| ? | help; Q Save & Put Away |

## What it writes

Nothing, except that **N** writes request pages into the ESPFuji mailbox file beside the tool (status requests
only: HELLO, WIFI, CLOCK, STATUS, TRACE; never SCAN, OPEN or READ). Disks, their desktop catalogs and parameter
memory are only read.

## What it cannot show (and says so)

- **The names on the desktop.** The Desktop Manager keeps each disk's desktop catalog open privately; the OS refuses
  any other program (OPEN 873). Disks are named by where they are connected, and by their volume names.
- **The boot ROM's own test results** ($180-$2AF) and the serial number: a tool runs in user mode. A later version
  may read them through the ESPFuji driver.
- **Slot card flag bits** (bootable, status program, icon, test card): CARDS_EQUIPPED gives a tool only the low 12
  bits of a card's ID. Cards are named from Apple's "I/O slot cards" sheet of 28 July 1984 (1 AppleNet, 2 2-Port,
  3 ProFile, 4 4-Port, 5 Priam) and ID 27 ($1B) as the Sun Remarketing SCSI card (LisaList2, 2025).
- **The year 2026.** A Lisa's clock keeps the years 1980-1995 only; tools that set it use a "twin year" with the same
  calendar (2026 -> 1987). Page N names the twin when ESPFuji's clock gives the real year.

## Building

Copy `sources/TTL-*.TEXT` to the Lisa as TTL/<name>.TEXT (TTL-MAIN.TEXT -> TTL/MAIN.TEXT and so on) and
`icon/TTLICONA.BIN` as TTL/ICON.BIN, then `R <TTL/MAKE` (compile, link, put the files in place as tool 419328,
compile the phrase file) and `R <TTL/INSTALL`.

Tested on a Lisa 2/10 with two ESProFiles (ESPFuji 1.1.1) and an Apple Parallel 2-Port card, and in LisaEm.

MIT licence. Tim O'Connor (bmwcyclist / GyroPilot), 2026.
