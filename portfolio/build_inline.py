#!/usr/bin/env python3
"""Build the self-contained CircleU portfolio page.

index.src.html references images as img/...; this script compresses each image that the page uses
into WebP, embeds it once as a data URI, and writes index.html. The page then needs no image requests,
so it still shows every picture on a poor or offline connection.

Usage (from the portfolio/ folder):  python3 build_inline.py
"""
import base64, io, json, re
from pathlib import Path
from PIL import Image

HERE = Path(__file__).resolve().parent
SRC = HERE / "index.src.html"
OUT = HERE / "index.html"

# (max width, quality) per folder
RULES = {
    "shot": (560, 76), "old": (460, 74), "board2": (1500, 76), "board": (1200, 74),
    "scene": (800, 74), "photo": (1200, 72), "podo": (360, 82),
}


def to_webp(path: Path, width: int, quality: int) -> bytes:
    im = Image.open(path)
    im = im.convert("RGBA") if im.mode in ("RGBA", "LA", "P") else im.convert("RGB")
    if im.width > width:
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, "WEBP", quality=quality, method=6)
    return buf.getvalue()


def data_uri(b: bytes, mime="image/webp") -> str:
    return f"data:{mime};base64," + base64.b64encode(b).decode()


def main():
    html = SRC.read_text(encoding="utf-8")

    # 1. which files does the page use? static paths plus whole folders for dynamically built paths
    used = set(re.findall(r"img/[A-Za-z0-9_\-]+/[A-Za-z0-9_.\-]+\.(?:jpg|png|webp)", html))
    for folder in re.findall(r"img/([a-z0-9]+)/\$\{", html):
        used |= {f"img/{folder}/{p.name}" for p in (HERE / "img" / folder).iterdir() if p.suffix in (".jpg", ".png", ".webp")}
    used.discard("img/icon.png")

    # 2. compress + embed once
    img_map, total = {}, 0
    for rel in sorted(used):
        p = HERE / rel
        w, q = RULES.get(p.parent.name, (800, 75))
        b = to_webp(p, w, q)
        total += len(b)
        img_map[rel] = data_uri(b)
    icon = Image.open(HERE / "img/icon.png").convert("RGBA").resize((64, 64), Image.LANCZOS)
    buf = io.BytesIO(); icon.save(buf, "PNG", optimize=True)
    icon_uri = data_uri(buf.getvalue(), "image/png")

    # 3. rewrite references: no src/href pointing at img/ any more
    html = html.replace('<link rel="icon" href="img/icon.png">', f'<link rel="icon" href="{icon_uri}">')
    html = html.replace('src="img/', 'data-s="img/')
    html = re.sub(r'style="background:url\((img/[^)]+)\) center/cover"', r'data-bg="\1" style="background:center/cover"', html)
    assert "lb.querySelector('img').src=z.dataset.zoom" in html, "lightbox hook changed"
    html = html.replace("lb.querySelector('img').src=z.dataset.zoom", "lb.querySelector('img').src=U(z.dataset.zoom)")
    leftover = re.findall(r'(?:src|href)="img/', html)
    assert not leftover, leftover

    # 4. resolver: runs as nodes appear, before first paint
    resolver = (
        "<script>window.IMG_MAP=" + json.dumps(img_map, separators=(",", ":")) + ";"
        "window.U=function(p){return IMG_MAP[p]||p};"
        "(function(){function fix(n){if(n.nodeType!==1)return;var a=[];if(n.matches&&n.matches('[data-s],[data-bg]'))a.push(n);"
        "if(n.querySelectorAll)a=a.concat([].slice.call(n.querySelectorAll('[data-s],[data-bg]')));"
        "a.forEach(function(e){if(e.dataset.s&&!e.getAttribute('src'))e.src=U(e.dataset.s);"
        "if(e.dataset.bg&&!e.dataset.done){e.dataset.done=1;e.style.backgroundImage='url('+U(e.dataset.bg)+')'}})}"
        "new MutationObserver(function(ms){ms.forEach(function(m){m.addedNodes.forEach(fix)})}).observe(document.documentElement,{childList:true,subtree:true});"
        "document.addEventListener('DOMContentLoaded',function(){fix(document.body)})})();</script>\n"
    )
    html = html.replace("<body>", "<body>\n" + resolver, 1)
    OUT.write_text(html, encoding="utf-8")
    print(f"{len(img_map)} images, {total/1024:.0f} KB compressed, index.html {OUT.stat().st_size/1024:.0f} KB")


if __name__ == "__main__":
    main()
