"""README banners: docs/banner.jpg (English) and docs/banner-zh.jpg (Traditional Chinese), 2000x600.
Run: python -I tools/make_banner.py <NotoSerifTC-SemiBold.ttf>
The subtitle uses the cover's brown-to-yellow-green gradient (lesion brown into chlorotic yellow-green)."""
import sys, pathlib
from PIL import Image, ImageDraw, ImageFont

ROOT = pathlib.Path(__file__).resolve().parent.parent
W, H = 2000, 600
SERIF_TC = sys.argv[1]
GEORGIA = 'C:/Windows/Fonts/georgia.ttf'
GEORGIA_B = 'C:/Windows/Fonts/georgiab.ttf'
MONO = str(ROOT.parent / 'agri-CPJ-zhang26/assets-raw/fonts/IBMPlexMono-Regular.ttf')
INK, INK2 = (29, 29, 31), (66, 66, 69)
GRAD = [(107, 52, 16), (138, 75, 18), (156, 122, 20), (143, 168, 30), (78, 143, 46)]


def base():
    im = Image.new('RGB', (W, H), (228, 233, 238))
    ph = Image.open(ROOT / 'web/assets/img/cover/wheat-stem-rust-1600.jpg').convert('RGB')
    ph = ph.resize((W, round(ph.height * W / ph.width)), Image.LANCZOS)
    top = (ph.height - H) // 2
    im.paste(ph.crop((0, top, W, top + H)), (0, 0))
    # silver-white into cyan veil over the photo, strongest on the left (as on the light cover)
    veil = Image.new('RGBA', (W, H))
    vd = ImageDraw.Draw(veil)
    stops = [(0, (228, 233, 238, 246)), (.42, (222, 231, 236, 238)), (.58, (200, 228, 234, 214)), (.76, (162, 220, 228, 148)), (1, (140, 210, 222, 40))]
    for x in range(W):
        t = x / (W - 1)
        for (a, ca), (b, cb) in zip(stops, stops[1:]):
            if a <= t <= b:
                u = (t - a) / (b - a)
                vd.line([(x, 0), (x, H)], fill=tuple(round(ca[i] + (cb[i] - ca[i]) * u) for i in range(4)))
                break
    return Image.alpha_composite(im.convert('RGBA'), veil)


def gradient_text(im, xy, text, font):
    d = ImageDraw.Draw(im)
    box = d.textbbox(xy, text, font=font)
    mask = Image.new('L', im.size, 0)
    ImageDraw.Draw(mask).text(xy, text, font=font, fill=255)
    grad = Image.new('RGBA', im.size)
    gd = ImageDraw.Draw(grad)
    x0, x1 = box[0], box[2]
    for x in range(x0, x1 + 1):
        t = (x - x0) / max(1, x1 - x0) * (len(GRAD) - 1)
        i = min(int(t), len(GRAD) - 2)
        u = t - i
        c = tuple(round(GRAD[i][k] + (GRAD[i + 1][k] - GRAD[i][k]) * u) for k in range(3))
        gd.line([(x, box[1] - 4), (x, box[3] + 4)], fill=c + (255,))
    im.paste(grad, (0, 0), mask)


def make(lang):
    im = base()
    d = ImageDraw.Draw(im)
    F = ImageFont.truetype
    x0 = 96
    d.text((x0, 84), 'Computers and Electronics in Agriculture · 254 (2026) 112404', font=F(MONO, 24), fill=INK2)
    d.text((x0 - 6, 124), 'Agri-CPJ', font=F(GEORGIA_B, 160), fill=INK)
    if lang == 'en':
        gradient_text(im, (x0, 334), 'Write the leaf down first, then let a judge pick', F(GEORGIA_B, 50))
        d.text((x0, 410), 'Crop disease diagnosis without training · a paper walkthrough', font=F(GEORGIA, 32), fill=INK2)
        team = [('Group 5', F(GEORGIA_B, 34)), ('   F115118101 ', F(GEORGIA, 30)), ('李郅陞', F(SERIF_TC, 32)), ('   F115118104 ', F(GEORGIA, 30)), ('張任沂', F(SERIF_TC, 32))]
    else:
        gradient_text(im, (x0, 330), '先把葉子寫成文字，再讓評審挑答案', F(SERIF_TC, 56))
        d.text((x0, 412), '免訓練的作物病害診斷 · 論文導讀', font=F(SERIF_TC, 32), fill=INK2)
        team = [('第五組', F(SERIF_TC, 34)), ('   F115118101 ', F(GEORGIA, 30)), ('李郅陞', F(SERIF_TC, 32)), ('   F115118104 ', F(GEORGIA, 30)), ('張任沂', F(SERIF_TC, 32))]
    d.rounded_rectangle([x0, 488, x0 + 60, 494], radius=3, fill=(201, 194, 58))
    x = x0
    for text, font in team:
        y = 507 if font.path == SERIF_TC else 512
        d.text((x, y), text, font=font, fill=INK)
        x = d.textbbox((x, y), text, font=font)[2]
    d.text((W - 560, H - 34), 'Photo: Yue Jin, USDA ARS (public domain), via Wikimedia Commons', font=F(GEORGIA, 18), fill=(250, 250, 248))
    out = ROOT / 'docs' / ('banner.jpg' if lang == 'en' else 'banner-zh.jpg')
    im.convert('RGB').save(out, 'JPEG', quality=84, optimize=True, progressive=True)
    print(out.name, out.stat().st_size // 1024, 'KB')


make('en')
make('zh')
