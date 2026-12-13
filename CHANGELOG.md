# Lisa TattleTale changelog

## 2.0.1 -- 13 December 2026 -- RELEASE (a fix)
- **Page R's ROM helper has its own driver id, 'TTLR'** (2.0 used 100). The Lisa OS keeps one code record per driver
  id, and 2.0 removed any entry it found with id 100 before attaching its own: so opening page R could take away
  another tool's driver (seen with the ESPFuji Driver test tool, whose test driver also uses 100). 2.0.1 removes an
  entry only when its id is 'TTLR' and it answers the identify call as TTLR ROM; anything else is left alone.
- The helper driver itself (SYSTEM.CD_TTLROM, 1,536 bytes) is unchanged: the id is given by the tool when it attaches
  the helper. A Lisa that already has the helper from 2.0 is not asked again.
- Tested as 2.0.1 REV A on the Lisa 2/10 (10 Dec): page R read boot ROM H (all 16,384 bytes = the public dump), I/O
  ROM ID $88 and the 2-port card's ROM 1.00 (= the public dump 341-0193-A). In LisaEm, with the ESPFuji Driver tool
  open: 2.0's page R removes that tool's driver, 2.0.1's does not. The release differs from REV A only in the version
  text (same length). Workshop 3.0 build = PC cross-compiler build, byte for byte.

## 2.0 -- 3 December 2026 -- RELEASE
- 2.0 REV B as tested on the Lisa 2/10 (3 Dec): only the version text changed (padded to the same length, so the
  program is byte for byte the tested one apart from those letters). The About box names the ROM page and the helper.
- **Page R: the ROMs themselves**, through a 1,536-byte read-only helper driver (SYSTEM.CD_TTLROM) that the tool puts
  on the start-up disk only after Y. Boot ROM version and checksum word, all 16,384 bytes compared with the public
  dumps (B, C, D, F, H, 3A); the I/O board ROM's ID byte; each slot card's ROM, its version and the public dump it
  matches. T shows every sum. On the 2/10: boot ROM H and card ROM 1.00 (341-0193-A), both the same as the dumps.
- **Saved configurations (W, F, L, X) and comparisons (K)**: plain Workshop text files on the tool's disk; compare two,
  or one with this Lisa now (RETURN); lines that change by themselves (clock, free space) left out unless A; a hex
  number counts as a number in a comparison.
- **A scroll bar** on long pages; questions shown as a black bar; the serial number on the Summary page.
- Fixed on the way: a question line one character longer than its field (would have overwritten memory); a ROM box
  could split across two parts; a helper left attached by a crash is now reused.

## 1.1 (REV A-F, 28 Nov - 1 Dec 2026) -- test builds, never released
- Saving, comparing, the scroll bar and the serial number (see 2.0); six fixes from Tim's REV E test on the 2/10.

## 1.0 -- November 2026 -- RELEASE
- REV G released as 1.0 (Tim, 18 Nov): the version and the About box say 1.0; the About box ends "T. O'Connor
  (bmwcyclist), 2026."; "a later version" instead of "a later REV" on page R.
- Two hard disks on one card: S says "hard disks on ports 1 and 2" (was "hard disk on port 1, and more"; Tim's
  2/10 with a ProFile on each 2-port connector, 18 Nov).
- Free space never shows below 0: a full volume reads "0 KB free", "100% used" and "Full: no space left."
  (the OS's free count can dip below 0 when it adds directory pages; the 2/10 showed "-3 KB free").
## 0.1 REV G -- 18 Nov 2026 -- tested on the Lisa 2/10 (18 Nov, 22:15)
- Boxes on every plain page (V, C, D, M, P, R, ?); R plain in words; the last part's foot line says what the key
  does (back to part 1 / next disk / asks again); clock range "years 1980-1995 only" (S) and the twin year (N);
  slot cards named from Apple's "I/O slot cards" sheet (28 Jul 1984) and the Sun Remarketing SCSI card.
## 0.1 REV F -- 18 Nov 2026 -- tested on the Lisa 2/10 (18 Nov, 20:05)
- "Apple Parallel 2-Port card"; page N plain in four boxes (ESPFuji, Wi-Fi, Clocks, Activity); page C counts files
  that add up; "Its key again: next part." blinks while more parts follow.
## 0.1 REV E -- 18 Nov 2026 -- tested on the Lisa 2/10 (18 Nov, 16:37)
- Disks named by where they are connected; page C (what is on each disk); slot card names; pages cut into parts
  by blocks; proven that a tool cannot open a disk's desktop catalog (OPEN 873).
## 0.1 REV D -- 18 Nov 2026 -- tested on the Lisa 2/10
- Plain view (default) and technical view (T); page S in four boxes; drawn marks; the window 700 wide.
## 0.1 REV C / REV B -- 17 Nov 2026
- Page N: what ESPFuji reports (firmware, Wi-Fi, clocks, requests); UTC note and the time zone steps; pictures.
## 0.1 REV A -- 17 Nov 2026
- First build: summary, volumes, devices, memory, settings, boot ROM results, help.
