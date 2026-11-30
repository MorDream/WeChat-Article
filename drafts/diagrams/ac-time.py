# -*- coding: utf-8 -*-
"""AutoClip：两个素材案例的原片时长 vs 出片耗时。"""
from PIL import Image, ImageDraw, ImageFont

INK = "#1A1A1A"
SUB = "#6E6862"
MUTED = "#9A948B"
LINE = "#E2DCD1"
ACC = "#D97757"
GREY = "#C9C3B7"
BG = "#FFFFFF"

W, H = 760, 296
BOLD = "C:/Windows/Fonts/msyhbd.ttc"
REG = "C:/Windows/Fonts/msyh.ttc"

f_head = ImageFont.truetype(BOLD, 19)
f_lab = ImageFont.truetype(REG, 17)
f_val = ImageFont.truetype(BOLD, 17)
f_note = ImageFont.truetype(REG, 15)
f_cost = ImageFont.truetype(BOLD, 16)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

X0, MAXX = 168, 448          # 条形起点、180 分钟对应宽度
MAXMIN = 180.0
scale = MAXX / MAXMIN
BAR_H = 24


def bar(y, minutes, color, label, cost=None):
    w = max(3, int(minutes * scale))
    d.rounded_rectangle([X0, y, X0 + w, y + BAR_H], radius=5, fill=color)
    d.text((X0 + w + 10, y + 3), label, font=f_val, fill=INK if color == ACC else SUB)
    if cost:
        tw = f_cost.getlength(cost)
        d.text((W - 26 - tw, y + 3), cost, font=f_cost, fill=ACC)


def group(y, head, sub):
    d.text((24, y), head, font=f_head, fill=INK)
    if sub:
        d.text((24 + f_head.getlength(head) + 8, y + 3), sub, font=f_note, fill=MUTED)


group(22, "有现成字幕的访谈", "英文，1 小时 43 分")
bar(58, 103, GREY, "原片 103 分钟")
bar(94, 7.5, ACC, "出片 7.5 分钟", "模型费 9 分钱")

group(160, "没有字幕的播客", "中文，2 小时 52 分，本机听写")
bar(196, 172, GREY, "原片 172 分钟")
bar(232, 29.5, ACC, "出片 29.5 分钟", "模型费 2 毛")

img.save("drafts/assets/diag-ac-time.png")
print("saved", img.size)
