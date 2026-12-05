"""Draw the entry image: a WhatsApp-style group-chat screenshot.

The joke: Budi sends a loving message meant for his girlfriend into the
family group chat ("KELUARGA BESAR"), tries to delete it, and his parents
react. Drawn deterministically with PIL from vector shapes and DejaVu
fonts; no photo, no external assets. Output: entry.png, 576x1024.
"""

import os

from PIL import Image, ImageDraw, ImageFont

W, H = 576, 1024
FONT_DIR = "/usr/share/fonts/truetype/dejavu"

# WhatsApp-ish palette
TEAL_DARK = (7, 94, 84)
TEAL = (0, 128, 105)
CHAT_BG = (239, 234, 226)
OUT_BG = (217, 253, 211)
IN_BG = (255, 255, 255)
TEXT = (17, 27, 33)
TIME_GRAY = (102, 119, 129)
TICK_BLUE = (83, 189, 235)
CHIP_BG = (255, 255, 255)
CHIP_TEXT = (84, 101, 111)
DEL_BG = (253, 243, 198)
DEL_TEXT = (134, 150, 160)
NAME_COLORS = {"Ibu": (211, 47, 47), "Ayah": (25, 118, 210), "Tante Sari": (123, 31, 162)}


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_STATUS = font("DejaVuSans-Bold.ttf", 20)
F_HEAD_NAME = font("DejaVuSans-Bold.ttf", 29)
F_HEAD_SUB = font("DejaVuSans.ttf", 19)
F_CHIP = font("DejaVuSans-Bold.ttf", 19)
F_NAME = font("DejaVuSans-Bold.ttf", 22)
F_MSG = font("DejaVuSans.ttf", 24)
F_TIME = font("DejaVuSans.ttf", 17)
F_INPUT = font("DejaVuSans.ttf", 24)
F_AVATAR = font("DejaVuSans-Bold.ttf", 26)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap, returns list of lines."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_h(draw, lines, fnt, lh):
    return len(lines) * lh


def draw_ticks(draw, x, y, color=TICK_BLUE, s=9):
    """Double check-mark (read receipts), pointing down-right."""
    for dx in (0, 7):
        draw.line([(x + dx, y + 5), (x + dx + 4, y + 9), (x + dx + 10, y - 1)],
                  fill=color, width=2)
    return x + 18


def draw_battery(draw, x, y, pct=12):
    w, h = 34, 18
    draw.rounded_rectangle([x, y, x + w, y + h], radius=4, outline=(255, 255, 255), width=2)
    draw.rectangle([x + w + 1, y + 5, x + w + 4, y + h - 5], fill=(255, 255, 255))
    inner = int((w - 5) * pct / 100)
    draw.rectangle([x + 3, y + 3, x + 3 + max(inner, 2), y + h - 3], fill=(255, 80, 80))


def draw_signal(draw, x, y):
    for i, bh in enumerate((5, 9, 13, 17)):
        draw.rectangle([x + i * 6, y + 17 - bh, x + i * 6 + 4, y + 17], fill=(255, 255, 255))


def draw_wifi(draw, cx, y):
    for r in (16, 11, 6):
        draw.arc([cx - r, y - r, cx + r, y + r], start=225, end=315,
                 fill=(255, 255, 255), width=2)
    draw.ellipse([cx - 2, y - 2, cx + 2, y + 2], fill=(255, 255, 255))


def bubble(draw, x, y, w, h, fill, tail=None):
    """Rounded bubble; tail is 'left' or 'right' (small triangle at top)."""
    draw.rounded_rectangle([x, y, x + w, y + h], radius=16, fill=fill)
    if tail == "left":
        draw.polygon([(x + 2, y + 6), (x - 8, y + 2), (x + 2, y + 22)], fill=fill)
    elif tail == "right":
        draw.polygon([(x + w - 2, y + 6), (x + w + 8, y + 2), (x + w - 2, y + 22)], fill=fill)


def msg_out(draw, y, lines, time="23:41"):
    """Outgoing (green) bubble, right aligned. Returns bottom y."""
    max_w = 400
    lw = max(draw.textlength(ln, font=F_MSG) for ln in lines)
    tw0 = draw.textlength(time, font=F_TIME)
    # reserve room for time+ticks beside the last line, like WhatsApp does
    lw_last = draw.textlength(lines[-1], font=F_MSG)
    bw = min(max_w, int(max(lw, lw_last + tw0 + 48)) + 28)
    bh = len(lines) * 29 + 22
    x = W - 16 - bw
    bubble(draw, x, y, bw, bh, OUT_BG, tail="right")
    ty = y + 10
    for ln in lines:
        draw.text((x + 14, ty), ln, font=F_MSG, fill=TEXT)
        ty += 29
    tw = draw.textlength(time, font=F_TIME)
    tx = x + bw - int(tw) - 24
    ty2 = y + bh - 21
    draw.text((tx, ty2), time, font=F_TIME, fill=TIME_GRAY)
    draw_ticks(draw, tx + int(tw) + 5, ty2 + 7)
    return y + bh


def msg_in(draw, y, sender, lines, time="23:42"):
    """Incoming (white) bubble with coloured sender name. Returns bottom y."""
    max_w = 400
    lw = max(draw.textlength(ln, font=F_MSG) for ln in lines)
    name_w = draw.textlength(sender, font=F_NAME)
    tw0 = draw.textlength(time, font=F_TIME)
    lw_last = draw.textlength(lines[-1], font=F_MSG)
    bw = min(max_w, int(max(lw, name_w, lw_last + tw0 + 18)) + 28)
    bh = len(lines) * 29 + 28 + 22
    x = 16
    bubble(draw, x, y, bw, bh, IN_BG, tail="left")
    draw.text((x + 14, y + 9), sender, font=F_NAME, fill=NAME_COLORS[sender])
    ty = y + 38
    for ln in lines:
        draw.text((x + 14, ty), ln, font=F_MSG, fill=TEXT)
        ty += 29
    tw = draw.textlength(time, font=F_TIME)
    draw.text((x + bw - int(tw) - 12, y + bh - 21), time, font=F_TIME, fill=TIME_GRAY)
    return y + bh


def main():
    img = Image.new("RGB", (W, H), CHAT_BG)
    d = ImageDraw.Draw(img)

    # ---- status bar ----
    d.rectangle([0, 0, W, 36], fill=TEAL_DARK)
    d.text((18, 7), "23:47", font=F_STATUS, fill=(255, 255, 255))
    draw_signal(d, 392, 10)
    d.text((420, 7), "4G", font=F_STATUS, fill=(255, 255, 255))
    draw_wifi(d, 478, 24)
    draw_battery(d, 500, 9)
    d.text((540, 7), "12%", font=font("DejaVuSans.ttf", 18), fill=(255, 255, 255))

    # ---- header ----
    d.rectangle([0, 36, W, 132], fill=TEAL)
    # back arrow (chevron)
    d.line([(46, 68), (30, 84), (46, 100)], fill=(255, 255, 255), width=4)
    # avatar circle
    d.ellipse([58, 56, 122, 120], fill=(38, 132, 120))
    d.text((72, 76), "KB", font=F_AVATAR, fill=(255, 255, 255))
    # name + typing subtitle
    d.text((136, 58), "KELUARGA BESAR", font=F_HEAD_NAME, fill=(255, 255, 255))
    d.text((136, 94), "Ayah sedang mengetik...", font=F_HEAD_SUB, fill=(174, 223, 211))
    # video + call icons (simple outlines)
    d.rounded_rectangle([478, 72, 512, 96], radius=5, outline=(255, 255, 255), width=3)
    d.polygon([(512, 78), (530, 70), (530, 98), (512, 90)], fill=(255, 255, 255))
    # phone handset: small mobile-phone outline
    d.rounded_rectangle([540, 70, 556, 100], radius=4, outline=(255, 255, 255), width=3)
    d.line([(545, 94), (551, 94)], fill=(255, 255, 255), width=2)

    # ---- date chip ----
    chip = "HARI INI"
    cw = int(d.textlength(chip, font=F_CHIP)) + 36
    cx = (W - cw) // 2
    d.rounded_rectangle([cx, 150, cx + cw, 184], radius=17, fill=CHIP_BG)
    d.text((cx + 18, 156), chip, font=F_CHIP, fill=CHIP_TEXT)

    # ---- messages ----
    y = 196
    y = msg_out(d, y, wrap(d, "Sayang, semalam luar biasa. Aku masih mikirin kamu.", F_MSG, 400), "23:41") + 8
    y = msg_out(d, y, wrap(d, "Nanti malam lanjut lagi ya? Aku sayang kamu.", F_MSG, 400), "23:41") + 8
    # deleted message (grey system bubble)
    del_text = "Budi menghapus pesan ini"
    dw = int(d.textlength(del_text, font=F_MSG)) + 28
    dx = (W - dw) // 2
    d.rounded_rectangle([dx, y, dx + dw, y + 42], radius=14, fill=DEL_BG)
    d.text((dx + 14, y + 8), del_text, font=F_MSG, fill=DEL_TEXT)
    y += 42 + 8
    y = msg_in(d, y, "Ibu", wrap(d, "Budi?? Ini grup keluarga.", F_MSG, 400), "23:42") + 8
    y = msg_in(d, y, "Ayah", wrap(d, "BUDI.", F_MSG, 400), "23:42") + 8
    y = msg_in(d, y, "Tante Sari", wrap(d, "Saya screenshot ya.", F_MSG, 400), "23:42") + 8
    y = msg_out(d, y, wrap(d, "MAAF SALAH GRUP!!", F_MSG, 400), "23:43") + 8
    y = msg_in(d, y, "Ibu", wrap(d, "Nanti malam kita bicara.", F_MSG, 400), "23:43") + 8
    y = msg_in(d, y, "Ayah", wrap(d, "Siapa 'sayang' itu, Budi.", F_MSG, 400), "23:44") + 8
    print("messages end at y =", y, "(input bar starts 924)")

    # ---- input bar ----
    d.rectangle([0, 924, W, 996], fill=(240, 242, 245))
    d.rounded_rectangle([12, 936, 500, 984], radius=24, fill=(255, 255, 255))
    d.text((30, 948), "Pesan", font=F_INPUT, fill=(134, 150, 160))
    # smiley + clip icons inside bar
    d.ellipse([428, 946, 452, 970], outline=(134, 150, 160), width=2)
    d.ellipse([434, 954, 437, 957], fill=(134, 150, 160))
    d.ellipse([443, 954, 446, 957], fill=(134, 150, 160))
    d.arc([434, 954, 448, 968], start=20, end=160, fill=(134, 150, 160), width=2)
    # mic button
    d.ellipse([516, 936, 564, 984], fill=TEAL)
    d.rounded_rectangle([534, 946, 546, 966], radius=6, fill=(255, 255, 255))
    d.arc([528, 956, 552, 976], start=0, end=180, fill=(255, 255, 255), width=2)
    d.line([(540, 974), (540, 980)], fill=(255, 255, 255), width=2)

    # ---- gesture bar ----
    d.rectangle([0, 996, W, H], fill=CHAT_BG)
    d.rounded_rectangle([216, 1008, 360, 1014], radius=3, fill=(60, 60, 60))

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG")
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
