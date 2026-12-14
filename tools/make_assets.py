"""Build web assets: cover photos (resized from Wikimedia originals) and the QR code.
Run: python -I tools/make_assets.py <dir-with-original-photos>
Originals are not kept in the repo; see web/assets/img/cover/CREDITS.md for sources."""
import sys, pathlib
from PIL import Image, ImageOps
import segno

SRC = pathlib.Path(sys.argv[1])
OUT = pathlib.Path(__file__).resolve().parent.parent / 'web' / 'assets'
# (source file, output name, focal point x, y as fraction)
PHOTOS = [
    ('wheat-stem-rust-field_PD.jpg', 'wheat-stem-rust', .5, .5),
    ('tomato-early-blight-leaves_CC-BY.jpg', 'tomato-early-blight', .5, .5),
    ('corn-northern-leaf-blight_CC-BY-SA.jpg', 'corn-northern-leaf-blight', .5, .5),
    ('tomato-late-blight-leaf_CC0.jpg', 'tomato-late-blight', .5, .5),
    ('cereal-powdery-mildew-leaves_CC-BY.jpg', 'cereal-powdery-mildew', .5, .45),
    ('potato-late-blight-leaf_CC-BY.jpg', 'potato-late-blight', .5, .5),
    ('tomato-septoria-leaf-spot_CC-BY.jpg', 'tomato-septoria', .5, .5),
]
for src, name, fx, fy in PHOTOS:
    im = ImageOps.exif_transpose(Image.open(SRC / src)).convert('RGB')
    for w, q in ((1600, 74), (800, 72)):
        h = round(w * 9 / 16)
        out = ImageOps.fit(im, (w, h), Image.LANCZOS, centering=(fx, fy))
        p = OUT / 'img' / 'cover' / f'{name}-{w}.jpg'
        out.save(p, 'JPEG', quality=q, optimize=True, progressive=True)
        print(p.name, p.stat().st_size // 1024, 'KB')

url = 'https://f115118101.github.io/Agri-CPJ/web/agri_cpj.html'
qr = segno.make(url, error='m')
qr.save(OUT / 'img' / 'qr.svg', scale=1, border=0, dark='#1B1C1B', light=None, xmldecl=False, svgns=True, nl=False)
print('qr version', qr.version)
