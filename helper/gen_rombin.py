"""gen_rombin.py DRIVER.OBJ OUT.TEXT  28 Nov 2026: the TTLROM driver file as Lisa Pascal, so that TattleTale carries it
inside itself and needs no second file beside the tool.  Writes a unit-less include: procedure RbFill fills
rbBuf (array[0..383] of longint = 1,536 bytes) word by word, and rbLen / rbSum (s1, s2 of the bytes, as the
driver computes sums) so the tool can check its copy before and after writing it.  Big-endian longints, as the
68000 stores them; values above $7FFFFFFF written as negative decimals (no hex: a hex literal is read as a
16-bit integer when it fits, and $80000000 cannot be written at all)."""
import sys, struct
src, out = sys.argv[1], sys.argv[2]
b = open(src, 'rb').read()
assert len(b) % 512 == 0 and 0 < len(b) <= 2048, len(b)
n = len(b) // 4
s1 = s2 = 0
for x in b:
    s1 = (s1 + x) % 65536
    s2 = (s2 + s1) % 65536
L = []
L.append('{ TTL-ROMBIN.TEXT  made by gen_rombin.py from %s (%d bytes) -- do not edit }' % (__import__('os').path.basename(src), len(b)))
L.append('{ s1 %d  s2 %d }' % (s1, s2))
L.append('')
L.append('procedure RbFill (var rb : rrBufT; var rbLen, rbS1, rbS2 : longint);')
L.append('{ The driver file SYSTEM.CD_TTLROM, %d bytes, into rb (rrBufT, TtlRomRd). }' % len(b))
L.append('var k : integer;')
L.append('begin')
L.append('   for k := 0 to %d do rb.w[k] := 0;' % (n - 1))
for i in range(n):
    v = struct.unpack('>i', b[4 * i:4 * i + 4])[0]
    if v == 0:
        continue
    lit = str(v) if v != -2147483648 else '(-2147483647 - 1)'
    L.append('   rb.w[%d] := %s;' % (i, lit))
L.append('   rbLen := %d;' % len(b))
L.append('   rbS1 := %d;' % s1)
L.append('   rbS2 := %d' % s2)
L.append('end;')
open(out, 'w', newline='\n', encoding='latin-1').write('\n'.join(L) + '\n')
print(out, len(b), 'bytes', n, 'longints', 's1', s1, 's2', s2)
