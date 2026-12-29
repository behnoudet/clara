#!/usr/bin/env python3
import base64, os, re, sys
sys.path.insert(0, os.path.expanduser("~/workspace/custom-connectors/custom.github/bin"))
from github import api

REPO = "behnoudet/clara"
ROOT = os.path.expanduser("~/workspace/clara-public")

# secret scan of what we publish
files = {
    "README.md": os.path.join(ROOT, "README.new.md"),
    "assets/banner.png": os.path.join(ROOT, "assets/banner.png"),
    "assets/social-preview.png": os.path.join(ROOT, "assets/social-preview.png"),
    "assets/gallery.png": os.path.join(ROOT, "assets/gallery.png"),
    "assets/architecture.png": os.path.join(ROOT, "assets/architecture.png"),
}
pat = re.compile(r"(ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|sk-[A-Za-z0-9]{20,}|"
                 r"\d{8,10}:[A-Za-z0-9_-]{30,}|-----BEGIN [A-Z ]*PRIVATE KEY|AIza[A-Za-z0-9_-]{30,})")
for rel, path in files.items():
    data = open(path, "rb").read()
    if rel.endswith(".md") and pat.search(data.decode("utf-8", "ignore")):
        sys.exit(f"SECRET SCAN HIT in {rel}")
print("secret scan clean")

st, repo = api("GET", f"/repos/{REPO}")
assert st == 200 and repo["private"] is False, (st, repo)
print("repo public ok:", repo.get("description"), "| homepage:", repo.get("homepage"), "| topics:", repo.get("topics"))

st, ref = api("GET", f"/repos/{REPO}/git/ref/heads/main")
head = ref["object"]["sha"]
st, commit = api("GET", f"/repos/{REPO}/git/commits/{head}")
base_tree = commit["tree"]["sha"]
print("head", head[:7])

tree = []
for rel, path in files.items():
    data = open(path, "rb").read()
    st, blob = api("POST", f"/repos/{REPO}/git/blobs",
                   {"content": base64.b64encode(data).decode(), "encoding": "base64"})
    assert st == 201, (rel, st, blob)
    tree.append({"path": rel, "mode": "100644", "type": "blob", "sha": blob["sha"]})
    print("blob", rel, len(data))

st, new_tree = api("POST", f"/repos/{REPO}/git/trees", {"base_tree": base_tree, "tree": tree})
assert st == 201, (st, new_tree)
st, new_commit = api("POST", f"/repos/{REPO}/git/commits", {
    "message": "docs: graphic upgrade — banner, gallery, architecture, download buttons",
    "tree": new_tree["sha"], "parents": [head]})
assert st == 201, (st, new_commit)
st, upd = api("PATCH", f"/repos/{REPO}/git/refs/heads/main", {"sha": new_commit["sha"]})
assert st == 200, (st, upd)
print("pushed commit", new_commit["sha"][:7])

# ---- release notes upgrade ----
st, rel = api("GET", f"/repos/{REPO}/releases/tags/v1.0.3")
assert st == 200, (st, rel)
print("release id", rel["id"], "assets:", [(a["name"], a["size"]) for a in rel["assets"]])
notes = """![Clara — کلارا](https://raw.githubusercontent.com/behnoudet/clara/main/assets/banner.png)

<div dir="rtl">

## کلارا ۱٫۰٫۳ — Clara v1.0.3

مشاور و مربی مطالعهٔ هوشمند فارسی‌زبان؛ حالا روی **تلگرام، وب، اندروید و ویندوز** با یک حساب واحد.

### ⬇️ دانلود

| بستر | فایل | حجم |
|---|---|---|
| 🪟 ویندوز (نصب) | [Clara-Setup-1.0.3.exe](https://github.com/behnoudet/clara/releases/download/v1.0.3/Clara-Setup-1.0.3.exe) | ۸۱٫۹ مگابایت |
| 🪟 ویندوز (پرتابل) | [Clara-Portable-1.0.3.exe](https://github.com/behnoudet/clara/releases/download/v1.0.3/Clara-Portable-1.0.3.exe) | ۸۱٫۶ مگابایت |
| 🤖 اندروید | [clara-rn-arm64.apk](https://github.com/behnoudet/clara/releases/download/v1.0.3/clara-rn-arm64.apk) | ۳۲٫۲ مگابایت |
| 🌐 وب / PWA | [clara.iphr.qzz.io/app](https://clara.iphr.qzz.io/app) | بدون نصب |
| ✈️ تلگرام | [@ClaraStudyBot](https://t.me/ClaraStudyBot) | — |

### ✨ در این نسخه

- 🪟 **نسخهٔ ویندوز** — نصب‌کننده و پرتابل؛ برنامهٔ دسکتاپ کلارا با آیکون و پنجرهٔ خودش
- 🤖 **اپ اندروید React Native** — سبک (فقط arm64)، راست‌چین، روشن/تاریک، لودینگ کتاب ورق‌خورنده
- 🧪 آزمون داخل اپ از هر موضوعی + دفترچهٔ PDF با وزیرمتن و فرمول LaTeX
- 📅 برنامه‌ریز روزانه و هفتگی + برنامهٔ هفتگی با هوش مصنوعی
- 🃏 فلش‌کارت با تکرار فاصله‌دار SM-2 و ابزارهای PDF (خلاصه، پادکست، آزمون)
- 👥 شش نقش کاربری با منو و سبک آزمون شخصی‌سازی‌شده
- 🔑 سهمیهٔ رایگان روزانه یا کلید شخصی Gemini (BYOK)

### 📲 نصب

**ویندوز:** فایل Setup را اجرا کنید؛ اگر SmartScreen هشدار داد «More info → Run anyway» را بزنید. نسخهٔ Portable بدون نصب اجرا می‌شود.
**اندروید:** APK را دانلود و نصب کنید (اندروید ۷+، گوشی ۶۴بیتی)؛ در صورت نیاز اجازهٔ نصب از مرورگر/فایل‌ها را بدهید.
**ورود:** در ربات تلگرام `/login` بزنید و کد را در اپ وارد کنید — یک حساب برای همهٔ بسترها.

![نگاهی به کلارا](https://raw.githubusercontent.com/behnoudet/clara/main/assets/gallery.png)

</div>

---

**Clara v1.0.3** — a formal, fully RTL Persian AI study mentor on Telegram, web/PWA, Android (React Native) and Windows (Electron). In-app quizzes on any topic, daily + AI weekly planner, SM-2 flashcards, PDF tools, six role-adapted experiences, BYOK Gemini. Sign in everywhere with a `/login` code from [@ClaraStudyBot](https://t.me/ClaraStudyBot). Full guide: [README](https://github.com/behnoudet/clara#readme).
"""
st, upd = api("PATCH", f"/repos/{REPO}/releases/{rel['id']}",
              {"name": "Clara v1.0.3 — کلارا ۱٫۰٫۳", "body": notes})
assert st == 200, (st, upd)
print("release notes updated:", upd["html_url"], "assets kept:", len(upd["assets"]))

# verify tree + raw links
st, tree_now = api("GET", f"/repos/{REPO}/git/trees/main?recursive=1")
paths = [t["path"] for t in tree_now["tree"]]
print("tree files:", len(paths))
bad = [p for p in paths if p.endswith(("worker.js", ".keystore", ".jks")) or "mobile/src" in p]
print("sensitive paths in public repo:", bad or "none")
for p in ("assets/banner.png", "assets/gallery.png", "assets/architecture.png", "assets/social-preview.png"):
    print(p, "in tree:", p in paths)
