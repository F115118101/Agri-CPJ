"""README banner: docs/banner.jpg (2000x600). Run: python -I tools/make_banner.py <cwTeXQFangsong-Medium.ttf>"""
import sys, pathlib
from PIL import Image, ImageDraw, ImageFont, ImageFilter
ROOT = pathlib.Path(__file__).resolve().parent.parent
W, H = 2000, 600
bg = (242, 242, 239)
im = Image.new('RGB', (W, H), bg)
# photo on the right, faded into the page colour
ph = Image.open(ROOT / 'web/assets/img/cover/wheat-stem-rust-1600.jpg').convert('RGB')
pw = 1150
ph = ph.resize((pw, round(ph.height * pw / ph.width)), Image.LANCZOS)
top = (ph.height - H) // 2
ph = ph.crop((0, top, pw, top + H))
mask = Image.new('L', (pw, H), 255)
md = ImageDraw.Draw(mask)
for x in range(560):
    md.line([(x, 0), (x, H)], fill=round(255 * (x / 560) ** 1.6))
im.paste(ph, (W - pw, 0), mask)
# MLU-style green wash: bottom band and top-right corner
wash = Image.new('RGBA', (W, H), (0, 0, 0, 0))
wd = ImageDraw.Draw(wash)
for y in range(140):
    wd.line([(0, H - y), (W - pw + 200, H - y)], fill=(84, 150, 58, round(48 * (1 - y / 140))))
im = Image.alpha_composite(im.convert('RGBA'), wash).convert('RGB')
d = ImageDraw.Draw(im)
F = lambda p, s: ImageFont.truetype(p, s)
mono = F(str(ROOT.parent / 'agri-CPJ-zhang26/assets-raw/fonts/IBMPlexMono-Regular.ttf'), 24)
geo = F('C:/Windows/Fonts/georgia.ttf', 168)
fang = F(sys.argv[1], 54)
fang2 = F(sys.argv[1], 34)
ink, ink2, green, yellow = (27, 28, 27), (70, 71, 68), (54, 124, 43), (255, 222, 0)
x0 = 96
d.text((x0, 86), 'Computers and Electronics in Agriculture · 254 (2026) 112404', font=mono, fill=ink2)
d.text((x0 - 6, 128), 'Agri-CPJ', font=geo, fill=ink)
d.rectangle([x0, 362, x0 + 64, 368], fill=yellow)
d.text((x0 + 84, 336), '先把葉子寫成文字，再讓評審挑答案', font=fang, fill=ink)
d.text((x0, 424), '免訓練的作物病害診斷 · 論文導讀', font=fang2, fill=ink2)
d.line([(x0, 494), (x0 + 760, 494)], fill=(189, 188, 182), width=2)
d.text((x0, 512), '第五組　F115118101 李郅陞　F115118104 張任沂', font=fang2, fill=ink)
cap = F('C:/Windows/Fonts/georgia.ttf', 18)
d.text((W - 560, H - 34), 'Photo: Yue Jin, USDA ARS (public domain), via Wikimedia Commons', font=cap, fill=(240, 240, 236))
out = ROOT / 'docs' / 'banner.jpg'
im.save(out, 'JPEG', quality=84, optimize=True, progressive=True)
print(out, out.stat().st_size // 1024, 'KB')
