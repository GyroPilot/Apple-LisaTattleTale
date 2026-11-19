"""draw_icon.py  17-Nov-2026  Lisa TattleTale icon art, 48 x 32, dark = ink: a Lisa (screen at the left,
the drive slot at the right) looked at through a magnifying glass.  Then lisaicon2.py (copied from
lfb-work/lfb_rev_e/icon) packs it into a Lisa icon font file on the proven T419307ICON.bin structure."""
from PIL import Image, ImageDraw
W, H = 48, 32
im = Image.new('L', (W, H), 255)
d = ImageDraw.Draw(im)
# the Lisa: body
d.rectangle([2, 3, 36, 24], outline=0)
d.rectangle([3, 4, 35, 23], outline=0)
# screen (left two thirds)
d.rectangle([5, 6, 22, 19], outline=0)
# lines of text on the screen
for y in (9, 12, 15):
    d.line([8, y, 18, y], fill=0)
# drive slot at the right
d.rectangle([25, 9, 33, 11], outline=0)
# feet / keyboard base
d.rectangle([4, 25, 34, 27], outline=0)
# magnifying glass: lens over the lower right, handle down to the corner
cx, cy, r = 33, 16, 7
d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=255, outline=0)
d.ellipse([cx - r + 1, cy - r + 1, cx + r - 1, cy + r - 1], outline=0)
# an 'i' in the lens
d.line([cx, cy - 3, cx, cy - 3], fill=0)
d.line([cx, cy - 1, cx, cy + 3], fill=0)
# handle
for k in range(0, 8):
    d.line([cx + 5 + k, cy + 5 + k, cx + 6 + k, cy + 5 + k], fill=0)
    d.line([cx + 5 + k, cy + 6 + k, cx + 6 + k, cy + 6 + k], fill=0)
im.save('ttl_icon_A.png')
big = im.resize((W * 8, H * 8), Image.NEAREST)
big.save('ttl_icon_A_x8.png')
print('ok')
