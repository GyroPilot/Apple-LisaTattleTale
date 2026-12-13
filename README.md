# Lisa TattleTale

A system information tool for the Apple Lisa Office System, in the spirit of TattleTech: what the Office System
tells a tool about the Lisa it runs on. The machine and its memory, each disk by where it is connected (built-in
hard disk, floppy, a slot card's port), what is on each disk, the devices and slot cards, parameter memory and the
hardware settings, the ROMs themselves (boot ROM, I/O board ROM, each slot card's ROM, matched to the public dumps),
and what an ESPFuji ESProFile reports about itself and its Wi-Fi. Version 2.0 adds the ROM page, saving and comparing
configurations, a scroll bar and the serial number. Version 2.0.1 gives the ROM page's helper its own driver id, so it
no longer disturbs another tool's driver.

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
| R | the ROMs: boot ROM version and checksum, the I/O board ROM, each slot card's ROM, each compared with the public dumps (through a small helper, see below) |
| N | network: the ESPFuji on this tool's ESProFile (firmware, Wi-Fi, clocks, activity) |
| T | plain or technical view |
| W | save this Lisa's configuration in a text file on the tool's disk |
| F | the saved files (L shows one, X deletes one) |
| K | compare two saved files, or one with this Lisa now (RETURN) |
| ? | help; Q Save & Put Away |

## Features

**In general**
- Eight information pages, each on one key and in the Look menu; every page is read fresh each time its key is
  pressed.
- Two views of every page: plain (framed boxes, plain words) and technical (the OS call, device numbers, IDs and
  ecodes behind each value).
- Long pages come in parts; the foot line says what the key does next (next part, next disk, back to part 1, asks
  again), and the "next part" line blinks while more follow.
- Small pictures beside the text: a memory bar, a used/free bar per disk, the three slots as boxes, a Wi-Fi fan lit
  by the signal, an ESP32 memory bar, a disk glyph, check marks and warning triangles.
- Writes only what is listed under "What it writes" below. What a tool cannot read is said on the page, not guessed.
- A scroll bar on long pages; questions are shown as a black bar on the foot line.
- Help page, About box, Set Aside, Save & Put Away.

**S: summary**
- Machine: the model from the I/O board (Lisa 1 with Twiggy drives, Lisa 2/10, 2/5 style, Lisa 2 without a built-in
  disk), memory with a bar, keyboard ID, start-up disk.
- Disks: each mounted volume with its free space; a warning when one is nearly full or full.
- Slots and devices: the three slots with the card names and what is attached ("hard disks on ports 1 and 2"), and
  the number of devices.
- Clock: date and time, or "not set", with the note that a Lisa clock keeps the years 1980-1995 only.
- Technical view: also the tool's own path, and the size and version fields of the system files.

**V: volumes**
- The number of disk devices and how many have a volume mounted.
- Each disk by where it is connected: built-in hard disk, floppy, upper or lower Twiggy, parallel port, a slot
  card's port.
- Volume name (the start-up disk is marked), percent used, used and free space, file count, a used/free bar.
- "Nearly full" above 95 percent and "Full: no space left"; free space never shows below 0.
- "No disk in it" for an empty floppy drive, "no volume mounted" otherwise.
- Technical view: device name, removable or not, open files, ecodes.

**C: what is on each disk**
- Tools with their names and tool numbers (Apple's tools and the GyroPilot series by name, others by number); a
  tool whose program file is missing is flagged.
- Documents and stationery, each with the tool that made it.
- The folder count, and the blocks used by tools, by documents, by the desktop's own files and by everything else.
- C after the last part shows the next disk. Up to 40 tools and 40 documents a disk are listed; beyond that the
  page says how many more there are.

**D: devices and slot cards**
- Every device the OS lists, built-in first: name, position (slot, serial chip, parallel port, built-in disk, Sony
  port, console), channel, device number, driver, kind, and whether a volume is mounted.
- Slot cards by name: AppleNet, Apple Parallel 2-Port, ProFile, 4-Port and Priam (from Apple's "I/O slot cards"
  sheet of 28 July 1984) and the Sun Remarketing SCSI card; any other card by its ID.

**M: memory**
- Total memory in bytes (the boot ROM's count, 2 MB at most) and the CPU board; memory kept back by parameter
  memory.
- This tool's own process: swap space, code segment size, process number, parent, priority; its data segments with
  their size in memory and on disk.
- Says that the OS gives a tool no free-memory figure for the whole Lisa.

**P: settings**
- Parameter memory (read only): version, time stamp, check sum, configured devices, start-up device, contrast,
  dim, beep, mouse, long memory test, mouse scaling, double-click, screen dim delay, key repeat.
- The hardware library now: contrast, dim level, speaker volume, seconds until the screen dims, key repeat timing,
  screen size in pixels, keyboard ID and legends, millisecond timer.

**R: the ROMs (2.0)**
- One box per ROM: the boot ROM's version (B, C, D, F, H, 3A) and whether its checksum word is the standard one, and
  all 16,384 bytes compared with the public dumps; the I/O board ROM's ID byte (2/10 family, 2/5, Twiggy); each slot
  card's ROM, its version (2-port card: 1.00 ...) and the public dump it matches. The numbers (two sums over every
  byte) are in the technical view and in a saved file.
- A tool cannot read the ROMs itself (bus error); a driver can. The first time, page R asks before it puts its
  1,536-byte read-only helper, SYSTEM.CD_TTLROM, on the start-up disk (Y / N); N leaves the disk alone.
- Also: what the boot ROM tests at power-on, what a tool can see of it and what it cannot.
- Technical view: every item of the ROM's result area ($180-$2AF) by address, each with what the OS gives instead,
  if anything (from Apple's boot ROM source, revision 2H).

**N: network (ESPFuji)**
- ESPFuji: firmware version, time since power-up, ESP32 memory free and at its lowest, with a bar.
- Wi-Fi: status, signal in dBm and in words with the fan picture, IP address, which of the saved networks is in
  use, and, when not connected, why in words (no network of that name in reach, the network refused the login,
  signal lost, login expired, it left the network).
- Clocks: ESPFuji's clock and the Lisa's clock side by side, with the twin year explained.
- Activity: requests taken and answered, pages served, the last web page's size and whether it is still open, and
  how many requests this page wrote.
- Technical view: each answer word for word (HELLO, WIFI, CLOCK, STATUS, TRACE), and the steps to set ESPFuji's
  time zone.
- When nothing answers the page says why: the tool is not on the ESProFile that runs ESPFuji, the mailbox file is
  missing, or nothing answered in time. Both mailbox file names are found ("ESPFuji Mailbox" and the older
  MAILBOX.DATA).

**W, F, K: saved configurations (2.0)**
- W saves every page in the technical view, and the serial number, as a Workshop text file TTL.CONFIG.nn.TEXT on the
  tool's disk (not the Wi-Fi network or ESPFuji's addresses). F lists the saved files on every disk; L shows one with
  a scroll bar; X deletes one.
- K compares two saved files, or one with this Lisa as it is now (RETURN): changed lines, lines only in the old one,
  lines only in the new one. Lines that change by themselves (clock, free space, this process) are left out unless
  you press A.

## What it writes

- **W** writes the saved files on the tool's disk; **X** deletes one.
- **R** puts the 1,536-byte read-only helper SYSTEM.CD_TTLROM on the start-up disk, only after Y. Its bytes are inside
  the tool, so nothing has to travel beside it. It reads only the I/O ROM byte, the boot ROM, and the ROM half of each
  slot that has a card.
- **N** writes request pages into the ESPFuji mailbox file beside the tool (status requests only: HELLO, WIFI, CLOCK,
  STATUS, TRACE; never SCAN, OPEN or READ).

Disks, their desktop catalogs and parameter memory are only read.

## What it cannot show (and says so)

- **The names on the desktop.** The Desktop Manager keeps each disk's desktop catalog open privately; the OS refuses
  any other program (OPEN 873). Disks are named by where they are connected, and by their volume names.
- **The boot ROM's own test results** in low memory ($180-$2AF): not read yet. A later version may read them with
  the same helper as page R. (The serial number is shown since 2.0: the OS gives it to any tool.)
- **Slot card flag bits** (bootable, status program, icon, test card): CARDS_EQUIPPED gives a tool only the low 12
  bits of a card's ID. Cards are named from Apple's "I/O slot cards" sheet of 28 July 1984 (1 AppleNet, 2 2-Port,
  3 ProFile, 4 4-Port, 5 Priam) and ID 27 ($1B) as the Sun Remarketing SCSI card (LisaList2, 2025).
- **The year 2026.** A Lisa's clock keeps the years 1980-1995 only; tools that set it use a "twin year" with the same
  calendar (2026 -> 1987). Page N names the twin when ESPFuji's clock gives the real year.

## Building

Copy `sources/TTL-*.TEXT` to the Lisa as TTL/<name>.TEXT (TTL-MAIN.TEXT -> TTL/MAIN.TEXT and so on;
TTL-ROMBIN.TEXT holds the helper driver's bytes, made from its source in `helper/`) and
`icon/TTLICONA.BIN` as TTL/ICON.BIN, then `R <TTL/MAKE` (compile, link, put the files in place as tool 419328,
compile the phrase file) and `R <TTL/INSTALL`.

Tested on a Lisa 2/10 with two ESProFiles and an Apple Parallel 2-Port card (1.0: 18 Nov 2026; 2.0: 3 Dec 2026, page
R read boot ROM H and the card's ROM 1.00, both the same as the public dumps; 2.0.1: 10 Dec 2026 as test build REV A,
the same readings plus I/O ROM ID $88), and in LisaEm. The Workshop 3.0 builds of 2.0 and 2.0.1 are byte-identical
to the PC cross-compiler builds.

MIT licence. Tim O'Connor (bmwcyclist / GyroPilot), 2026.
