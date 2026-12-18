#!/usr/bin/env python3
"""Banner công nghệ cho trang hạ an — 1200x600, tông navy + neon cyan."""
import math
from PIL import Image, ImageDraw, ImageFont, ImageFilter

OUT = "/data/user/0/ai.antigem/files/home/projects/share-page/assets"
W, H = 1200, 600
FONT_BOLD = "/system/fonts/DroidSans-Bold.ttf"
FONT_REG = "/system/fonts/Roboto-Regular.ttf"

CYAN = (56, 232, 255)
CYAN_SOFT = (126, 236, 255)
BLUE = (42, 108, 255)


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def make_bg():
    img = Image.new("RGB", (W, H))
    px = img.load()
    c1, c2 = (6, 11, 24), (13, 30, 58)
    for y in range(H):
        for x in range(W):
            t = x / W * 0.5 + y / H * 0.5
            px[x, y] = lerp(c1, c2, t)
    return img.convert("RGBA")


def add_glow_layer(img):
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.ellipse((-180, -220, 460, 320), fill=CYAN + (110,))
    d.ellipse((820, 300, 1420, 840), fill=BLUE + (110,))
    d.ellipse((380, 100, 820, 520), fill=(80, 60, 255, 38))
    layer = layer.filter(ImageFilter.GaussianBlur(150))
    return Image.alpha_composite(img, layer)


def add_grid(img):
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    step = 40
    for x in range(0, W + 1, step):
        d.line((x, 0, x, H), fill=CYAN + (14,), width=1)
    for y in range(0, H + 1, step):
        d.line((0, y, W, y), fill=CYAN + (14,), width=1)
    # fade grid toward centre so text stays clean
    mask = Image.new("L", (W, H), 255)
    md = ImageDraw.Draw(mask)
    md.ellipse((140, 40, W - 140, H - 40), fill=110)
    mask = mask.filter(ImageFilter.GaussianBlur(70))
    layer.putalpha(Image.composite(layer.getchannel("A"), Image.new("L", (W, H), 0), mask))
    return Image.alpha_composite(img, layer)


def add_circuits(d):
    traces = [
        [(0, 120), (120, 120), (160, 160), (230, 160)],
        [(0, 450), (150, 450), (200, 400), (300, 400)],
        [(W, 140), (W - 140, 140), (W - 190, 190), (W - 290, 190)],
        [(W, 470), (W - 160, 470), (W - 210, 420), (W - 320, 420)],
        [(60, 0), (60, 70), (110, 120)],
        [(W - 60, H), (W - 60, H - 80), (W - 110, H - 130)],
        [(90, H), (90, H - 60), (140, H - 110), (220, H - 110)],
    ]
    for pts in traces:
        d.line(pts, fill=CYAN + (105,), width=3, joint="curve")
        for p in (pts[0], pts[-1]):
            d.ellipse((p[0] - 6, p[1] - 6, p[0] + 6, p[1] + 6), fill=CYAN + (170,))
        # small inner node pads
        d.ellipse((pts[-1][0] - 11, pts[-1][1] - 11, pts[-1][0] + 11, pts[-1][1] + 11),
                  outline=CYAN + (90,), width=2)

    # chip pins / tiny tech blocks
    for x, y in ((210, 300), (990, 310)):
        d.rounded_rectangle((x - 26, y - 26, x + 26, y + 26), radius=8,
                            outline=CYAN + (110,), width=2)
        for i in range(3):
            off = -14 + i * 14
            d.line((x - 42, y + off, x - 26, y + off), fill=CYAN + (110,), width=2)
            d.line((x + 26, y + off, x + 42, y + off), fill=CYAN + (110,), width=2)
        d.rectangle((x - 9, y - 9, x + 9, y + 9), fill=CYAN + (90,))


def add_hud(d):
    arm = 34
    pad = 26
    col = CYAN + (160,)
    for (x, y, sx, sy) in (
        (pad, pad, 1, 1),
        (W - pad, pad, -1, 1),
        (pad, H - pad, 1, -1),
        (W - pad, H - pad, -1, -1),
    ):
        d.line((x, y, x + sx * arm, y), fill=col, width=4)
        d.line((x, y, x, y + sy * arm), fill=col, width=4)


def add_scanlines(img, step=6, alpha=10):
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    for y in range(0, H, step):
        d.line((0, y, W, y), fill=(255, 255, 255, alpha), width=1)
    return Image.alpha_composite(img, layer)


def glow_text(img, pos, text, font, fill, glow_color, blur=18, anchor="la"):
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.text(pos, text, font=font, fill=glow_color + (220,), anchor=anchor)
    glow = glow.filter(ImageFilter.GaussianBlur(blur))
    img = Image.alpha_composite(img, glow)
    d = ImageDraw.Draw(img)
    d.text(pos, text, font=font, fill=fill, anchor=anchor)
    return img


def main():
    img = make_bg()
    img = add_glow_layer(img)
    img = add_grid(img)

    # circuit layer with glow
    circ = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(circ)
    add_circuits(d)
    add_hud(d)
    glow = circ.filter(ImageFilter.GaussianBlur(7))
    img = Image.alpha_composite(img, glow)
    img = Image.alpha_composite(img, circ)
    img = add_scanlines(img)

    d = ImageDraw.Draw(img)

    # tiny top tag
    f_tag = ImageFont.truetype(FONT_REG, 24)
    tag = "//  KHO APK & MOD  //"
    bb = d.textbbox((0, 0), tag, font=f_tag)
    tw = bb[2] - bb[0]
    d.rounded_rectangle((W // 2 - tw // 2 - 22, 56, W // 2 + tw // 2 + 22, 96),
                        radius=20, fill=(8, 18, 36, 200), outline=CYAN + (120,), width=2)
    d.text((W // 2, 76), tag, font=f_tag, fill=CYAN_SOFT + (230,), anchor="mm")

    # main title
    f_title = ImageFont.truetype(FONT_BOLD, 164)
    img = glow_text(img, (W // 2, 208), "hạ an", f_title, (244, 252, 255, 255), CYAN,
                    blur=22, anchor="mm")
    d = ImageDraw.Draw(img)
    # subtle cyan gradient overlay on the lower part of title is skipped; add thin underline
    d.line((W // 2 - 210, 296, W // 2 + 210, 296), fill=CYAN + (140,), width=2)
    d.ellipse((W // 2 - 5, 291, W // 2 + 5, 301), fill=CYAN + (255,))

    # subtitle, letter-spaced
    f_sub = ImageFont.truetype(FONT_BOLD, 46)
    sub = "MOD GAME & APP"
    gap = 10
    widths = [d.textlength(c, font=f_sub) for c in sub]
    total = sum(widths) + gap * (len(sub) - 1)
    x = (W - total) / 2
    y = 350
    for c, w in zip(sub, widths):
        d.text((x, y), c, font=f_sub, fill=CYAN_SOFT + (240,))
        x += w + gap

    # pill handle
    f_h = ImageFont.truetype(FONT_REG, 36)
    handle = "TikTok: @trankhahann09"
    hb = d.textbbox((0, 0), handle, font=f_h)
    hw = hb[2] - hb[0] + 92
    hh = 74
    hx = (W - hw) // 2
    hy = 452
    # glow behind pill
    pl = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    pd = ImageDraw.Draw(pl)
    pd.rounded_rectangle((hx, hy, hx + hw, hy + hh), radius=hh // 2,
                         fill=(8, 20, 40, 235), outline=CYAN + (230,), width=3)
    pl_glow = pl.filter(ImageFilter.GaussianBlur(14))
    img = Image.alpha_composite(img, pl_glow)
    img = Image.alpha_composite(img, pl)
    d = ImageDraw.Draw(img)
    d.text((W // 2, hy + hh // 2), handle, font=f_h, fill=(240, 250, 255, 255), anchor="mm")

    out = img.convert("RGB")
    out.save(f"{OUT}/banner-haan-tech.png", optimize=True)
    print("saved", f"{OUT}/banner-haan-tech.png", out.size)


if __name__ == "__main__":
    main()
