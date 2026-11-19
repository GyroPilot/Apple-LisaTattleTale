Lisa TattleTale 1.0 (November 2026)      tool 419328      Tim O'Connor (bmwcyclist)

What the Lisa Office System tells a tool about your Lisa, page by page: the machine and its memory, each disk by
where it is connected, what is on each disk (tools with their numbers, documents and the tool that made them),
the devices and slot cards, parameter memory and the hardware settings, what the boot ROM tests, and what an
ESPFuji ESProFile reports about itself and its Wi-Fi.

Keys: S summary, V volumes, C what is on each disk, D devices, M memory, P settings, R boot ROM, N network
(ESPFuji), T plain or technical view, ? help, Q Save & Put Away. The same pages are in the Look menu. A page longer
than the window comes in parts: press its key again; "Its key again: next part." blinks while more parts follow.

Plain view (the default) shows each page in framed boxes in plain words. The technical view (T) adds the OS call
behind each value, device numbers, card IDs and ecodes.

Install: copy Lisa TattleTale from this floppy to your hard disk on the Lisa desktop (Duplicate, then drag the
copy). For page N, put it on the ESProFile that runs ESPFuji (it talks to ESPFuji through the mailbox file there).

It writes nothing, except that N writes status request pages into the ESPFuji mailbox file beside the tool. Disks,
their desktop catalogs and parameter memory are only read. What a tool cannot read (the names on the desktop, the
boot ROM's own test results, a slot card's flag bits) is said on the page, not guessed. A Lisa's clock keeps the
years 1980-1995 only: page N names the "twin year" (2026 -> 1987) when ESPFuji's clock gives the real year.

Slot cards are named from Apple's "I/O slot cards" sheet of 28 July 1984 (AppleNet, 2-Port, ProFile, 4-Port,
Priam) and the Sun Remarketing SCSI card (ID $1B, LisaList2 2025); any other card shows its ID.

Tested on a Lisa 2/10 (18 Nov 2026: two ESProFiles with ESPFuji 1.1.1, an Apple Parallel 2-Port card) and in
LisaEm. Source (MIT): github.com/GyroPilot/Apple-LisaTattleTale
