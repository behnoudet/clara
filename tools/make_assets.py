#!/usr/bin/env python3
"""Generate showcase graphics for behnoudet/clara (public repo)."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math, os

ROOT = os.path.expanduser("~/workspace")
OUT = os.path.join(ROOT, "clara-public/assets")
FONTS = os.path.join(ROOT, "clara-mobile/assets/fonts")
os.makedirs(OUT, exist_ok=True)

def font(name, size):
    return ImageFont.truetype(os.path.join(FONTS, f"Vazirmatn_{name}.ttf"), size)

BLACK, XB, BOLD, SEMI, MED = "900Black", "800ExtraBold", "700Bold", "600SemiBold", "500Medium"
GREEN = (18, 179, 116)
GREEN_L = (52, 224, 160)
INK = (240, 248, 244)
MUTED = (168, 196, 182)

def gradient(w, h, top=(4, 24, 18), bottom=(7, 52, 36)):
    img = Image.new("RGB", (w, h))
    d = ImageDraw.Draw(img)
    for y in range(h):
        t = y / max(h - 1, 1)
        d.line([(0, y), (w, y)], fill=tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3)))
    # soft radial glows
    glow = Image.new("RGB", (w, h), (0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([w * 0.55, -h * 0.55, w * 1.25, h * 0.75], fill=(10, 90, 58))
    gd.ellipse([-w * 0.25, h * 0.45, w * 0.35, h * 1.35], fill=(6, 60, 44))
    glow = glow.filter(ImageFilter.GaussianBlur(90))
    from PIL import ImageChops
    return ImageChops.screen(img, glow)

def rounded(img, radius):
    mask = Image.new("L", img.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, img.size[0], img.size[1]], radius, fill=255)
    out = img.convert("RGBA"); out.putalpha(mask); return out

def text_rtl(d, xy, s, fnt, fill, anchor="ra"):
    d.text(xy, s, font=fnt, fill=fill, anchor=anchor, direction="rtl", language="fa")

def chip(d, x, y, s, fnt):
    tw = d.textlength(s, font=fnt, direction="rtl", language="fa")
    w, h = tw + 44, 52
    d.rounded_rectangle([x - w, y, x, y + h], 26, fill=(13, 66, 46), outline=(30, 140, 95), width=2)
    d.ellipse([x - 32, y + 19, x - 18, y + 33], fill=GREEN_L)
    text_rtl(d, (x - 44, y + h / 2), s, fnt, INK, anchor="rm")
    return w

def banner(w, h, path, big=False):
    img = gradient(w, h)
    d = ImageDraw.Draw(img, "RGBA")
    # decorative rings right side behind icon
    icon_s = int(h * 0.78)
    icon = Image.open(os.path.join(ROOT, "clara/icon-noring-1024.png")).convert("RGB").resize((icon_s, icon_s), Image.LANCZOS)
    ix, iy = w - icon_s - int(w * 0.045), (h - icon_s) // 2
    cx, cy = ix + icon_s / 2, iy + icon_s / 2
    for r, a in [(icon_s * 0.62, 70), (icon_s * 0.74, 40)]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(52, 224, 160, a), width=3)
    img.paste(rounded(icon, int(icon_s * 0.22)), (ix, iy), rounded(icon, int(icon_s * 0.22)))
    d = ImageDraw.Draw(img, "RGBA")
    tx = ix - int(w * 0.045)
    title_f = font(BLACK, 118 if big else 104)
    text_rtl(d, (tx, h * 0.16), "کلارا", title_f, INK, anchor="ra")
    d.text((tx, h * 0.16 + (128 if big else 114)), "Clara", font=font(XB, 54), fill=GREEN_L, anchor="ra")
    sub_y = h * 0.16 + (212 if big else 192)
    text_rtl(d, (tx, sub_y), "مشاور و مربی مطالعهٔ هوشمند فارسی‌زبان", font(SEMI, 40 if big else 36), MUTED, anchor="ra")
    text_rtl(d, (tx, sub_y + 58), "Persian AI study mentor — Telegram · Web · Android · Windows",
             font(MED, 27), (130, 165, 148), anchor="ra")
    chips = ["آزمون هوشمند", "برنامه‌ریز هفتگی", "فلش‌کارت SM-2", "ابزار PDF"]
    x, y = tx, h - 96
    for c in chips:
        x -= chip(d, x, y, c, font(BOLD, 27)) + 16
    img.save(path, optimize=True)
    print(path, img.size)

banner(1600, 600, os.path.join(OUT, "banner.png"))
banner(1280, 640, os.path.join(OUT, "social-preview.png"), big=True)

# ---------- gallery: phone frames ----------
def phone(path, w=400):
    im = Image.open(path).convert("RGB")
    h = int(w * im.size[1] / im.size[0])
    im = im.resize((w, h), Image.LANCZOS)
    frame = Image.new("RGBA", (w + 24, h + 24), (0, 0, 0, 0))
    fd = ImageDraw.Draw(frame)
    fd.rounded_rectangle([0, 0, w + 24, h + 24], 52, fill=(16, 22, 20), outline=(70, 95, 85), width=3)
    frame.paste(rounded(im, 42), (12, 12), rounded(im, 42))
    fd.rounded_rectangle([(w + 24) / 2 - 52, 20, (w + 24) / 2 + 52, 40], 10, fill=(10, 14, 13))
    return frame

shots = [
    ("ui-preview-02-home-mobile.png", "خانه و آمار مطالعه"),
    ("ui-preview-03-plan-mobile.png", "برنامه‌ریز روزانه و هفتگی"),
    ("ui-preview-04-quiz-mobile.png", "آزمون داخل اپ"),
    ("ui-preview-06-chat-mobile.png", "گفتگو با کلارا"),
]
W, H = 2000, 1240
gal = gradient(W, H, top=(5, 26, 19), bottom=(6, 44, 31))
d = ImageDraw.Draw(gal, "RGBA")
text_rtl(d, (W - 70, 46), "نگاهی به کلارا", font(XB, 56), INK, anchor="ra")
d.text((70, 62), "A look inside Clara", font=font(SEMI, 34), fill=MUTED, anchor="la")
pw = 400
total = len(shots) * (pw + 24) + (len(shots) - 1) * 56
x = (W - total) // 2
for name, cap in shots:
    ph = phone(os.path.join(ROOT, "clara", name), pw)
    ph = ph.resize((pw + 24, int((pw + 24) * 0.98)), Image.LANCZOS) if False else ph
    # crop phone height to fit
    maxh = H - 300
    if ph.size[1] > maxh:
        ph = ph.crop((0, 0, ph.size[0], maxh))
    gal.paste(ph, (x, 170), ph)
    d = ImageDraw.Draw(gal, "RGBA")
    text_rtl(d, (x + ph.size[0] / 2, H - 92), cap, font(BOLD, 34), INK, anchor="ma")
    x += pw + 24 + 56
gal.save(os.path.join(OUT, "gallery.png"), optimize=True)
print("gallery", gal.size)

# ---------- architecture diagram ----------
W, H = 1600, 920
arch = gradient(W, H, top=(5, 26, 19), bottom=(6, 44, 31))
d = ImageDraw.Draw(arch, "RGBA")
text_rtl(d, (W - 60, 40), "معماری کلارا", font(XB, 52), INK, anchor="ra")
d.text((60, 54), "Architecture", font=font(SEMI, 32), fill=MUTED, anchor="la")

def box(x, y, w, h, title, lines, accent=False):
    fill = (10, 74, 48) if accent else (11, 42, 32)
    d.rounded_rectangle([x, y, x + w, y + h], 26, fill=fill, outline=(30, 140, 95), width=2)
    text_rtl(d, (x + w - 26, y + 20), title, font(XB, 33), INK, anchor="ra")
    ly = y + 78
    for ln in lines:
        text_rtl(d, (x + w - 26, ly), ln, font(MED, 26), MUTED, anchor="ra")
        ly += 40

def arrow(x1, y1, x2, y2):
    d.line([x1, y1, x2, y2], fill=GREEN_L, width=4)
    ang = math.atan2(y2 - y1, x2 - x1)
    for da in (2.65, -2.65):
        d.line([x2, y2, x2 + 20 * math.cos(ang + da), y2 + 20 * math.sin(ang + da)], fill=GREEN_L, width=4)

# clients (right, RTL flow) -> worker -> services (left)
box(1180, 140, 360, 175, "ربات تلگرام", ["@ClaraStudyBot", "گروه و خصوصی"])
box(1180, 335, 360, 175, "وب و PWA", ["clara.iphr.qzz.io", "نصب‌پذیر، راست‌چین"])
box(1180, 530, 360, 175, "اندروید و ویندوز", ["React Native · Electron", "APK و exe"])
box(560, 300, 440, 300, "Cloudflare Worker", ["یک فایل worker.js", "API و منطق اصلی", "Cron هر دقیقه", "سهمیه و کلید شخصی"], accent=True)
box(70, 150, 360, 170, "Durable Objects", ["دادهٔ هر کاربر", "برنامه، فلش‌کارت، آزمون"])
box(70, 360, 360, 175, "Gemini AI", ["چت، آزمون، برنامهٔ هفتگی", "خلاصه و پادکست PDF"])
box(70, 555, 360, 175, "Workers AI", ["تصویر و صدا", "TTS و تولید عکس"])
for y in (225, 415, 605):
    arrow(1180, y, 1005, 450)
arrow(560, 380, 435, 240)
arrow(560, 450, 435, 445)
arrow(560, 520, 435, 640)
text_rtl(d, (W - 60, H - 70), "همهٔ بسترها با یک حساب و یک کد ورود تلگرام کار می‌کنند.",
         font(SEMI, 30), MUTED, anchor="ra")
arch.save(os.path.join(OUT, "architecture.png"), optimize=True)
print("architecture", arch.size)
