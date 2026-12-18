"""Jeveration 一篇的配图：拼合论文原图（Fig 2 / Fig 5 裁切）+ 端到端延迟柱状图。"""

from PIL import Image, ImageDraw, ImageFont

INK = "#1A1A1A"
SUB = "#6E6862"
MUTED = "#9A948B"
LINE = "#D9D3C7"
ACCENT = "#D97757"
GREY = "#C6C0B5"
TRACK = "#F2EFE9"
BAR = "#8C9AA6"

BD = "C:/Windows/Fonts/msyhbd.ttc"
RG = "C:/Windows/Fonts/msyh.ttc"
SRC = "drafts/research/jev"


def f(size, bold=False):
    return ImageFont.truetype(BD if bold else RG, size)


def compose_mix(out):
    panels = [Image.open(f"{SRC}/x{x}.png").convert("RGB") for x in (861, 862, 863, 864)]
    p = 512
    gap = 8
    row_gap = 16
    head = 62
    W = p * 2 + gap
    H = head + p + row_gap + p
    img = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(img)
    fh = f(32, True)
    for i, txt in enumerate(["各选各的：拼不到一起", "Jeveration：共用一份状态"]):
        col = SUB if i == 0 else ACCENT
        x0 = i * (p + gap)
        tw = fh.getlength(txt)
        d.text((x0 + (p - tw) / 2, 12), txt, font=fh, fill=col)
    img.paste(panels[0], (0, head))
    img.paste(panels[1], (p + gap, head))
    img.paste(panels[2], (0, head + p + row_gap))
    img.paste(panels[3], (p + gap, head + p + row_gap))
    img.save(out, "PNG")
    print("saved", out, img.size)


def compose_i2i(out):
    panels = [Image.open(f"{SRC}/x{x}.png").convert("RGB") for x in (903, 904, 905, 906)]
    p = 384
    gap = 8
    row_gap = 16
    head = 58
    W = p * 2 + gap
    H = head + p + row_gap + p
    img = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(img)
    fh = f(30, True)
    for i, txt in enumerate(["给的图", "它画的"]):
        col = SUB if i == 0 else ACCENT
        x0 = i * (p + gap)
        tw = fh.getlength(txt)
        d.text((x0 + (p - tw) / 2, 12), txt, font=fh, fill=col)
    img.paste(panels[0], (0, head))
    img.paste(panels[1], (p + gap, head))
    img.paste(panels[2], (0, head + p + row_gap))
    img.paste(panels[3], (p + gap, head + p + row_gap))
    img.save(out, "PNG")
    print("saved", out, img.size)


def chart_latency(out):
    W = 620
    rows = [
        ("本文", 77.8, "accent", "77.8 毫秒"),
        ("Show-o Turbo", 94.1, "bar", "94.1 毫秒"),
        ("SANA-Sprint", 121.2, "bar", "121.2 毫秒"),
        ("FLUX schnell", 345.6, "bar", "345.6 毫秒"),
        ("Z-Image-Turbo", 1965.2, "bar", "1,965 毫秒"),
        ("MMaDA-8B", 3860.9, "bar", "3,861 毫秒"),
        ("Janus-Pro 7B", 9508.4, "bar", "9,508 毫秒"),
    ]
    top, bottom = 56, 18
    row_h = 46
    bar_h = 26
    x0, x1 = 158, 452
    scale = (x1 - x0) / 9508.4
    H = top + row_h * len(rows) + bottom
    img = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(img)
    d.text((16, 12), "出一张图要等多久（越短越好）", font=f(19, True), fill=INK)

    f_lab = f(17)
    f_val = f(17, True)
    y = top
    for name, val, kind, label in rows:
        d.text((16, y + 10), name, font=f_lab, fill=INK if kind == "accent" else SUB)
        d.rectangle([x0, y + 7, x1, y + 7 + bar_h], fill=TRACK)
        w = max(3, int(val * scale))
        d.rectangle([x0, y + 7, x0 + w, y + 7 + bar_h],
                    fill=ACCENT if kind == "accent" else BAR)
        d.text((x0 + w + 8, y + 10), label, font=f_val,
               fill=ACCENT if kind == "accent" else INK)
        y += row_h
    img.save(out, "PNG")
    print("saved", out, img.size)


if __name__ == "__main__":
    compose_mix("drafts/assets/fig1-mix.png")
    compose_i2i("drafts/assets/fig2-i2i.png")
    chart_latency("drafts/assets/diag-jev-speed.png")
