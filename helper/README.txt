SYSTEM.CD_TTLROM: Lisa TattleTale's read-only ROM helper (a Lisa OS configurable driver), REV A, 28 Nov 2026.

A tool cannot read the ROMs or I/O space itself (bus error); a driver can.  TattleTale 2.0 carries this driver's 1,536
bytes inside itself (sources/TTL-ROMBIN.TEXT) and writes it to the start-up disk only after the user presses Y on
page R.  The driver only reads: the I/O ROM version byte ($FCC031), the boot ROM ($FE0000-$FE3FFF), and the ROM half
of a slot that CARDS_EQUIPPED reports a card in.

SOURCE-TTLROM.TEXT   the driver (Lisa Pascal), built with Apple's driver support objects from the Workshop's
                     configurable-driver kit (DRIVERASM, DRIVERMAIN, OSINTPASLIB; Apple's, not included here) and
                     linked with the -O (no OS data) option.
gen_rombin.py        turns the built driver file into sources/TTL-ROMBIN.TEXT (the bytes as Pascal constants).

Tested on a Lisa 2/10 (29 Nov and 3 Dec 2026): boot ROM H and the 2-port card's ROM 1.00, both byte-identical to
the public dumps.
