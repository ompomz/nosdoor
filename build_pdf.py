#!/usr/bin/env python3
"""「〇〇とはじめるNostr」フライヤー 印刷用PDFビルダー

使い方:  python3 build_pdf.py index.html flyer.pdf
依存:    pip install weasyprint pymupdf

なぜ2層合成なのか:
  紙吹雪(.confetti)はカードの上に重ねるが、スクリーンショット(.shot)と
  QRコードの上には絶対に被せない、というのがこのフライヤーのルール。
  ブラウザ(Chrome等)では CSS の z-index で正しく描画されるが、
  WeasyPrint では z-index の重ね順が効かないため、PDF生成時だけ
  「紙吹雪なしの土台」と「紙吹雪だけの層」を、画像の矩形をくり抜いて合成する。
"""
import sys
import pymupdf
from weasyprint import HTML

src, out = sys.argv[1], sys.argv[2]
html = open(src, encoding="utf-8").read()

# 土台: 紙吹雪を消した版
base_html = html.replace(
    "</body>",
    "\n<style>.confetti{display:none !important}</style>\n</body>", 1)
# 紙吹雪だけ: 背景を透明にし、紙吹雪以外を消す（紙吹雪は .page の中にあるので
# .page 自体は消さず、中身の .top/.bottom とガーランドだけ消す）
conf_html = html.replace(
    "</body>",
    "\n<style>body{background:transparent !important}"
    " .garland,.top,.bottom{display:none !important}</style>\n</body>", 1)

import io
base_pdf = HTML(string=base_html, base_url=".").write_pdf()
conf_pdf = HTML(string=conf_html, base_url=".").write_pdf()

base = pymupdf.open(stream=base_pdf, filetype="pdf")
conf = pymupdf.open(stream=conf_pdf, filetype="pdf")
page = base[0]
W, H = page.rect.width, page.rect.height

# 保護する画像（shot と QR）の矩形を実測し、3pt の余白を付ける
holes = []
for info in page.get_image_info():
    r = info["bbox"]
    if r[2] - r[0] > W * 0.9:  # 全面画像は対象外
        continue
    holes.append(pymupdf.Rect(r[0] - 3, r[1] - 3, r[2] + 3, r[3] + 3))

# 穴の補集合を矩形タイルに分解し、その範囲だけ紙吹雪層を重ねる
ys = sorted({0.0, H} | {h.y0 for h in holes} | {h.y1 for h in holes})
for y0, y1 in zip(ys, ys[1:]):
    if y1 - y0 < 0.5:
        continue
    active = sorted(
        [h for h in holes if h.y0 < y1 - 0.1 and h.y1 > y0 + 0.1],
        key=lambda h: h.x0)
    x = 0.0
    for h in active:
        if h.x0 > x:
            t = pymupdf.Rect(x, y0, h.x0, y1)
            page.show_pdf_page(t, conf, 0, clip=t)
        x = max(x, h.x1)
    if x < W:
        t = pymupdf.Rect(x, y0, W, y1)
        page.show_pdf_page(t, conf, 0, clip=t)

base.save(out, garbage=4, deflate=True)
print(f"saved: {out}")
