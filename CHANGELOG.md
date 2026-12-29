# Changelog — تغییرات کلارا

History of Clara releases. Download the latest version from
[Releases](../../releases/latest).

تاریخچهٔ نسخه‌های منتشرشدهٔ کلارا. دانلود آخرین نسخه از بخش
[Releases](../../releases/latest) امکان‌پذیر است.

## v1.1.2 — 2026-12-29 (study panel / پنل مطالعه)

- **New: Study panel in the Android app** — study totals for today, the
  last 7 and 30 days, a 7-day trend chart, per-subject breakdown,
  daily-goal progress, quick session logging (subject, minutes and
  optional test counts) and recent-session history
- Bug fixes and stability improvements
- **جدید: پنل مطالعه در اپ اندروید** — آمار مطالعهٔ امروز و ۷ و ۳۰ روز
  اخیر، نمودار روند هفتگی، تفکیک بر اساس درس، پیشرفت هدف روزانه و ثبت
  سریع جلسهٔ مطالعه
- رفع چند باگ و بهبود پایداری

## v1.1.1 — 2026-12-29 (offline + connection fallback / آفلاین و مسیر جایگزین)

- Android app v1.1.1: automatic fallback between clara.iphr.qzz.io and
  personal.behnoudet.workers.dev when one route is filtered/unreachable
  (last working route is remembered), short timeouts, clear error message
- Offline entry with the saved session; cached dashboard, planner,
  flashcards and chat history; offline banner; planner/flashcard changes
  made offline are queued and sync on reconnect; network errors never
  log the user out
- Website/PWA favicon and home-screen icons use the Clara artwork
  (/favicon.ico, /icon-192.png, /icon-512.png)
- Windows exe unchanged from v1.1.0 (web shell; no rebuild needed)
- اپ اندروید: فالبک خودکار بین دو مسیر سرور، ورود آفلاین با نشست ذخیره‌شده،
  کش برنامه و فلش‌کارت و گفتگو و صف تغییرات آفلاین؛ فاوآیکون سایت با عکس کلارا

## v1.1.0 — 2026-12-29 (English support / پشتیبانی از انگلیسی)

**English**

- Clara is now fully bilingual: complete English support alongside Persian on
  the landing page, web/PWA, Android app, Windows app and Telegram bot
  (menus, help, settings, onboarding)
- One language preference stored on your profile — the bot, the app and
  Clara's replies stay in the same language; switch with `/language` in the
  bot or the language card in the app
- Clara answers, and generates quizzes and AI weekly plans, in your language
- English mode: LTR layout, Gregorian dates, Latin numerals, A–D quiz options;
  Persian mode keeps RTL, Jalali dates and Persian digits. Your own content is
  never auto-translated
- Android app updated to v1.1.0 (arm64 APK); Windows installer/portable rebuilt
  as 1.1.0

**فارسی**

- کلارا دوزبانه شد: پشتیبانی کامل از انگلیسی در کنار فارسی در صفحهٔ معرفی،
  وب‌اپ/PWA، اپ اندروید، نسخهٔ ویندوز و ربات تلگرام (منوها، راهنما، تنظیمات و
  شروع کار)
- انتخاب زبان در پروفایل ذخیره می‌شود تا ربات، اپ و پاسخ‌های کلارا هم‌زبان
  بمانند؛ تعویض با دستور `/language` در ربات یا کارت زبان در اپ
- کلارا به زبان شما پاسخ می‌دهد و آزمون و برنامهٔ هفتگی هوش مصنوعی را هم به
  همان زبان می‌سازد
- حالت انگلیسی: چیدمان چپ‌چین، تاریخ میلادی، ارقام لاتین و گزینه‌های A تا D؛
  حالت فارسی مثل قبل راست‌چین با تاریخ جلالی و ارقام فارسی. محتوای شخصی شما
  هرگز خودکار ترجمه نمی‌شود
- اپ اندروید به نسخهٔ ۱٫۱٫۰ رسید (APK نسخهٔ arm64) و نصب‌کننده و نسخهٔ پرتابل
  ویندوز هم با نسخهٔ 1.1.0 ساخته شدند

## v1.0.3 — 2026-12-29 (اپ اندروید)

- حذف حلقهٔ سبز آیکون؛ آیکون و اسپلش با آرت‌ورک رسمی کلارا
- اصلاح حاشیهٔ امن بالا و پایین (Safe Area) در همهٔ صفحه‌ها
- ترتیب تب‌های پایین برعکس شد (خانه سمت راست، متناسب با راست‌چین)
- کتاب لودینگ بلندتر و ضخیم‌تر؛ کارت سؤال و گزینه‌های آزمون بلندتر
- رفع باگ: باز کردن اپ در حالت آفلاین دیگر باعث خروج از حساب نمی‌شود،
  پیام چت حین لود پاک نمی‌شود، برنامه‌ریز پاسخ روزهای قبلی را قاطی نمی‌کند
  و بن‌بست فلش‌کارت رفع شد

## v1.0.2 — 2026-12-29 (اپ اندروید)

- اصلاح اسپلش (حذف تصویر پیش‌فرض)
- ورق خوردن واقعی کتاب لودینگ روی اندروید
- جاسازی بومی فونت وزیرمتن؛ کپشن لودینگ پررنگ از لحظهٔ اول

## v1.0.1 — 2026-12-29 (اپ اندروید)

- نسخهٔ سبک arm64-v8a برای گوشی‌های ۶۴بیتی

## v1.0.0 — 2026-12-29 (اپ اندروید)

- اولین نسخهٔ React Native: ورود با کد تلگرام، خانه و آمار، برنامه‌ریز
  روز/هفته، چت، آزمون داخل اپ، فلش‌کارت، انتخاب نقش و کلید شخصی؛
  فارسی راست‌چین با حالت روشن/تاریک

## نسخهٔ وب و ربات (Worker v13) — 2026-12-29

- رفع باگ‌های گسترده و مرتب‌سازی قالب چت (فاصلهٔ جمله‌ها، هایلایت نکته‌های مهم)
- مدیریت حافظهٔ گروه‌ها در ربات، بدون قفل شدن گروه
- ماندگاری ورود سایت با کوکی ۹۰ روزه و PWA نصب‌پذیر
- شش نقش کاربری با منو، تب و سبک آزمون شخصی‌سازی‌شده (نه فقط کنکور)
- برنامه‌ریز روزانه و برنامهٔ هفتگی با هوش مصنوعی
- آزمون داخل اپ با نتیجه و مرور پاسخ‌ها؛ دفترچهٔ PDF با فونت وزیرمتن و رندر LaTeX
- سهمیهٔ رایگان روزانه + کلید شخصی کاربر (BYOK) و پنل مدیریت مالک
- دامنهٔ اختصاصی [clara.iphr.qzz.io](https://clara.iphr.qzz.io/app) و آیکون جدید کلارا
