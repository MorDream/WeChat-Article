"""生成 Code Any Shape 一篇用的两张数据图（成功率对比 / 数据量阶梯）。"""

from PIL import Image, ImageDraw, ImageFont

INK = "#1A1A1A"
SUB = "#6E6862"
MUTED = "#9A948B"
LINE = "#D9D3C7"
ACCENT = "#D97757"
GREY = "#C6C0B5"
TRACK = "#F2EFE9"

BD = "C:/Windows/Fonts/msyhbd.ttc"
RG = "C:/Windows/Fonts/msyh.ttc"


def f(size, bold=False):
    return ImageFont.truetype(BD if bold else RG, size)


def chart_models(path):
    W = 560
    rows = [
        ("本文 4B 模型", 80.7, "accent"),
        ("GPT-6 Astra", 47.5, "bar"),
        ("Gemini 4 Argon", 44.3, "bar"),
        ("Claude Opus 5.5", 36.0, "bar"),
        ("CAD-Coder", 17.6, "bar"),
        ("Gemma 4 31B", 13.8, "bar"),
        ("它改之前（4B）", 0.0, "bar"),
        ("cadrille ※", 72.8, "grey"),
        ("CADEvolve ※", 70.5, "grey"),
    ]
    top, bottom = 44, 46
    row_h = 40
    bar_h = 24
    label_w = 168
    x0 = label_w
    x1 = W - 64
    scale = (x1 - x0) / 100.0

    H = top + row_h * len(rows) + 44 + bottom
    img = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(img)

    d.text((18, 12), "同一张考卷：给一张图，形状对不对", font=f(17, True), fill=INK)

    f_lab, f_val = f(14), f(15, True)
    y = top
    for name, val, kind in rows:
        if name == "cadrille ※":
            y += 12
            d.line([(18, y), (W - 18, y)], fill=LINE, width=1)
            d.text((18, y + 8), "下面两条读的不是一张图：另给 4 或 8 张真视角",
                   font=f(12), fill=MUTED)
            y += 32
        # label
        d.text((18, y + 4), name, font=f_lab, fill=INK if kind != "grey" else SUB)
        # track
        d.rectangle([x0, y + 3, x1, y + 3 + bar_h], fill=TRACK)
        # bar
        w = max(2, int(val * scale))
        color = ACCENT if kind == "accent" else (GREY if kind == "grey" else "#8C9AA6")
        d.rectangle([x0, y + 3, x0 + w, y + 3 + bar_h], fill=color)
        txt = f"{val}%"
        d.text((x0 + w + 8, y + 6), txt, font=f_val, fill=INK if kind != "grey" else SUB)
        y += row_h

    d.text((18, H - bottom + 4), "成功率＝程序跑出来的形状与原物差在 0.02 以内",
           font=f(12), fill=MUTED)
    img.save(path, "PNG")
    print("saved", path, img.size)


def chart_scale(path):
    W = 560
    rows = [
        ("只用 10% 数据", 48.6, "bar"),
        ("只用 25%", 60.6, "bar"),
        ("只用 50%", 68.3, "bar"),
        ("用满 617K", 75.1, "bar"),
        ("再加一轮 RL", 80.7, "accent"),
    ]
    top, bottom = 46, 34
    row_h = 46
    bar_h = 26
    label_w = 150
    x0 = label_w
    x1 = W - 64
    scale = (x1 - x0) / 100.0

    H = top + row_h * len(rows) + bottom
    img = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(img)
    d.text((18, 12), "数据喂得越多，做对的越多", font=f(17, True), fill=INK)

    f_lab, f_val = f(14), f(15, True)
    y = top
    for name, val, kind in rows:
        d.text((18, y + 6), name, font=f_lab, fill=INK)
        d.rectangle([x0, y + 5, x1, y + 5 + bar_h], fill=TRACK)
        w = max(2, int(val * scale))
        d.rectangle([x0, y + 5, x0 + w, y + 5 + bar_h],
                    fill=ACCENT if kind == "accent" else "#8C9AA6")
        d.text((x0 + w + 8, y + 9), f"{val}%", font=f_val, fill=INK)
        y += row_h

    d.text((18, H - bottom + 2), "RL＝我让它交作业、按形状对错给分，再改", font=f(12), fill=MUTED)
    img.save(path, "PNG")
    print("saved", path, img.size)


if __name__ == "__main__":
    chart_models("drafts/assets/diag-cas-models.png")
    chart_scale("drafts/assets/diag-cas-scale.png")
