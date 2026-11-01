#!/usr/bin/env python3
"""
Embed images into a VSL HTML template as base64 data URIs, producing one
self-contained file. Downscales anything wider than --maxw and re-encodes to
JPEG to keep the output lean.

Usage:
  python3 embed_images.py \
    --template assets/vsl-page-template.html \
    --out /mnt/user-data/outputs/sodt-vsl-page.html \
    --map AUCTION=assets/diagrams/auction.jpg \
          METHOD=assets/diagrams/testing-methodology.jpg \
          CBO=assets/diagrams/one-campaign-cbo.jpg \
          DCT=assets/diagrams/dct-3-2-2.jpg

Each KEY replaces the token __KEY__ in the template.
"""
import argparse, base64, io, sys
from PIL import Image


def data_uri(path, maxw, quality):
    im = Image.open(path).convert("RGB")
    if im.width > maxw:
        im = im.resize((maxw, int(im.height * maxw / im.width)), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=quality, optimize=True)
    b64 = base64.b64encode(buf.getvalue()).decode()
    return "data:image/jpeg;base64," + b64, len(b64)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--template", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--map", nargs="+", required=True,
                    help="KEY=path pairs; KEY replaces __KEY__ in the template")
    ap.add_argument("--maxw", type=int, default=1600)
    ap.add_argument("--quality", type=int, default=84)
    args = ap.parse_args()

    html = open(args.template, encoding="utf-8").read()
    total = 0
    for pair in args.map:
        if "=" not in pair:
            sys.exit(f"Bad --map entry (need KEY=path): {pair}")
        key, path = pair.split("=", 1)
        token = f"__{key}__"
        if token not in html:
            print(f"  warning: token {token} not found in template", file=sys.stderr)
        uri, size = data_uri(path, args.maxw, args.quality)
        html = html.replace(token, uri)
        total += size
        print(f"  embedded {key}: {size // 1024} KB  <- {path}")

    # Warn on any unresolved tokens so a placeholder never ships.
    import re
    leftover = set(re.findall(r"__([A-Z0-9_]+)__", html))
    if leftover:
        print(f"  warning: unresolved tokens still in output: {sorted(leftover)}",
              file=sys.stderr)

    open(args.out, "w", encoding="utf-8").write(html)
    print(f"wrote {args.out}  (~{(len(html)) // 1024} KB total, image payload ~{total // 1024} KB)")


if __name__ == "__main__":
    main()
