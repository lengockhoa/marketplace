#!/usr/bin/env python3
"""Office image editing with Pillow only. Never overwrites the input.
Usage: python3 imgtool.py <cmd> <in> <out> [options]
 info   <in>
 resize <in> <out> --width 1280 [--height H]        (keeps ratio if one side)
 fit    <in> <out> --width W --height H [--bg white] (letterbox to exact size)
 crop   <in> <out> --box L,T,R,B                     (pixels) | --ratio 16:9 (center)
 rotate <in> <out> --deg 90
 enhance<in> <out> [--brightness 1.1 --contrast 1.1 --sharp 1.2 --color 1.0]
 convert<in> <out>                                   (format from out extension; jpg/png/webp/pdf)
 compress <in> <out> [--quality 80 --max-kb 300]     (jpg/webp; shrinks until under max-kb)
 watermark <in> <out> --text "TEXT" [--opacity 90 --pos br]
 pad    <in> <out> --px 40 [--bg white]
 bg-white <in> <out>                                  (flatten transparency onto white)
"""
import argparse, io, os, sys
from PIL import Image, ImageEnhance, ImageDraw, ImageFont, ImageOps

def load(p):
    return ImageOps.exif_transpose(Image.open(p))

def save(im, out, quality=90):
    ext = os.path.splitext(out)[1].lower()
    if ext in (".jpg", ".jpeg") and im.mode in ("RGBA", "LA", "P"):
        bg = Image.new("RGB", im.size, "white"); bg.paste(im.convert("RGBA"), mask=im.convert("RGBA").split()[-1]); im = bg
    if ext in (".jpg", ".jpeg", ".webp"): im.save(out, quality=quality, optimize=True)
    elif ext == ".pdf": im.convert("RGB").save(out, "PDF", resolution=150)
    else: im.save(out)
    print(f"wrote {out} {im.size[0]}x{im.size[1]} {os.path.getsize(out)//1024}KB")

def main():
    a = argparse.ArgumentParser(); a.add_argument("cmd"); a.add_argument("inp"); a.add_argument("out", nargs="?")
    for k in ("width","height","px","quality","max-kb","opacity"): a.add_argument("--"+k, type=int)
    for k in ("box","ratio","bg","text","pos"): a.add_argument("--"+k)
    for k in ("deg","brightness","contrast","sharp","color"): a.add_argument("--"+k, type=float)
    o = a.parse_args()
    if o.out and os.path.abspath(o.out) == os.path.abspath(o.inp): sys.exit("refuse: output must differ from input")
    im = load(o.inp)
    if o.cmd == "info": print(im.format, im.size, im.mode, os.path.getsize(o.inp)//1024, "KB"); return
    if not o.out: sys.exit("need <out>")
    if o.cmd == "resize":
        w, h = im.size
        if o.width and o.height: nw, nh = o.width, o.height
        elif o.width: nw, nh = o.width, round(h*o.width/w)
        elif o.height: nw, nh = round(w*o.height/h), o.height
        else: sys.exit("need --width/--height")
        im = im.resize((nw, nh), Image.LANCZOS)
    elif o.cmd == "fit":
        im = ImageOps.pad(im.convert("RGBA"), (o.width, o.height), color=o.bg or "white", method=Image.LANCZOS)
    elif o.cmd == "crop":
        if o.box: im = im.crop(tuple(int(x) for x in o.box.split(",")))
        elif o.ratio:
            rw, rh = (int(x) for x in o.ratio.split(":")); w, h = im.size
            nw, nh = (w, round(w*rh/rw)) if w*rh <= h*rw else (round(h*rw/rh), h)
            l, t = (w-nw)//2, (h-nh)//2; im = im.crop((l, t, l+nw, t+nh))
        else: sys.exit("need --box or --ratio")
    elif o.cmd == "rotate": im = im.rotate(-(o.deg or 0), expand=True)
    elif o.cmd == "enhance":
        for cls, v in ((ImageEnhance.Brightness,o.brightness),(ImageEnhance.Contrast,o.contrast),(ImageEnhance.Color,o.color),(ImageEnhance.Sharpness,o.sharp)):
            if v: im = cls(im.convert("RGB") if im.mode not in ("RGB","RGBA") else im).enhance(v)
    elif o.cmd == "convert": pass
    elif o.cmd == "compress":
        q = o.quality or 80; ext = os.path.splitext(o.out)[1].lower()
        if ext not in (".jpg",".jpeg",".webp"): sys.exit("compress needs .jpg/.webp output")
        base = im.convert("RGB")
        while True:
            buf = io.BytesIO(); base.save(buf, "JPEG" if ext!=".webp" else "WEBP", quality=q, optimize=True)
            if not o.max_kb or buf.tell()//1024 <= o.max_kb or q <= 30:
                if o.max_kb and buf.tell()//1024 > o.max_kb: base = base.resize((int(base.width*.85), int(base.height*.85)), Image.LANCZOS); q = 70; continue
                break
            q -= 5
        save(base, o.out, q); return
    elif o.cmd == "watermark":
        im = im.convert("RGBA"); layer = Image.new("RGBA", im.size, (0,0,0,0)); dr = ImageDraw.Draw(layer)
        size = max(16, im.width//25)
        try: f = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Unicode.ttf", size)
        except Exception: f = ImageFont.load_default()
        bb = dr.textbbox((0,0), o.text or "", font=f); tw, th = bb[2]-bb[0], bb[3]-bb[1]; m = size//2
        pos = {"br":(im.width-tw-m, im.height-th-m*2), "bl":(m, im.height-th-m*2), "tr":(im.width-tw-m, m), "tl":(m, m), "c":((im.width-tw)//2,(im.height-th)//2)}[o.pos or "br"]
        dr.text(pos, o.text, font=f, fill=(255,255,255,o.opacity or 90), stroke_width=1, stroke_fill=(0,0,0,o.opacity or 90))
        im = Image.alpha_composite(im, layer)
    elif o.cmd == "pad": im = ImageOps.expand(im.convert("RGB"), border=o.px or 20, fill=o.bg or "white")
    elif o.cmd == "bg-white":
        im = im.convert("RGBA"); bg = Image.new("RGBA", im.size, "white"); im = Image.alpha_composite(bg, im).convert("RGB")
    else: sys.exit("unknown cmd")
    save(im, o.out, o.quality or 90)

if __name__ == "__main__": main()
