"""画两张数字卡片：困惑度阶梯、三个等待期。

用法：python drafts/diagrams/make_cards.py
"""

from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

INK = "#1A1A1A"
SUB = "#5E5A54"
MUTED = "#9A948B"
LINE = "#E2DCD2"
ACCENT = "#D97757"
BG = "#FFFFFF"

FONT_BOLD = "C:/Windows/Fonts/msyhbd.ttc"
FONT_REG = "C:/Windows/Fonts/msyh.ttc"


def fb(size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(FONT_BOLD, size)


def fr(size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(FONT_REG, size)


def rows_card(path: Path, title: str, rows: list[tuple[str, str]], key_w: int = 168) -> None:
    width = 620
    margin = 50
    row_h = 84
    top = margin
    head_h = 58
    height = top + head_h + row_h * len(rows) + 26

    img = Image.new("RGB", (width, height), BG)
    d = ImageDraw.Draw(img)

    d.text((margin, top), title, font=fb(27), fill=INK)

    y = top + head_h
    for num, text in rows:
        d.line([(margin, y), (width - margin, y)], fill=LINE, width=1)
        nf = fb(31)
        d.text((margin, y + 26), num, font=nf, fill=ACCENT)
        tf = fr(22)
        # 文字最多两行
        avail = width - margin * 2 - key_w
        if tf.getlength(text) <= avail:
            lines = [text]
        else:
            mid = len(text) // 2
            cut = text.find("，", mid - 6)
            if cut == -1:
                cut = mid
            else:
                cut += 1
            lines = [text[:cut], text[cut:]]
        ty = y + (row_h - len(lines) * 33) // 2 + 2
        for ln in lines:
            d.text((margin + key_w, ty), ln, font=tf, fill=SUB)
            ty += 33
        y += row_h

    d.line([(margin, y), (width - margin, y)], fill=LINE, width=1)
    img.save(path, "PNG")
    print(f"已生成 {path} {img.size}")


def main() -> None:
    out = Path("drafts/assets")
    out.mkdir(parents=True, exist_ok=True)

    rows_card(
        out / "diag-perplexity.png",
        "这个数每降一格，模型就换一种本事",
        [
            ("0.99", "能顺畅聊天（GPT-3.5）"),
            ("0.91", "会一步步推理（GPT-4）"),
            ("0.80 以下", "网安、数学出现突变"),
            ("0.76", "自己做出数学突破"),
            ("0.68 附近", "预判的下一台阶，未到"),
        ],
    )

    rows_card(
        out / "diag-waiting-days.png",
        "三个等待期，是三件不同的事",
        [
            ("14 天", "自家试点：不改进下一代"),
            ("6 周", "11 月推到明年 1 月"),
            ("60–90 天", "建议写进法律的期限"),
        ],
    )


if __name__ == "__main__":
    main()
