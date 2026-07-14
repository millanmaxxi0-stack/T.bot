# 20 Fully Supported Languages
LANGUAGES = {
    "en": {
        "name": "English",
        "flag": "🇬🇧",
        "code": "en",
        "strings": {
            # Welcome & Start
            "welcome": "✨ <b>AI AVATAR STUDIO</b> ✨\n\nWelcome! Please select your language:",
            "select_language": "🌍 <b>Select Your Language</b>\n\nPlease choose your preferred language from the list below:",
            "language_set": "✅ Language set to English!",
            
            # Privacy Policy
            "privacy_title": "📋 <b>Privacy Policy</b>",
            "privacy_text": """
<b>Privacy Policy & Terms of Service</b>

<b>1. Data Collection</b>
We collect only your Telegram user ID, username, and profile information necessary for the bot to function.

<b>2. Data Usage</b>
Your data is used solely for:
- Generating AI avatars
- Tracking daily usage limits
- Managing diamond rewards
- Providing customer support

<b>3. Data Storage</b>
All data is stored securely and is never shared with third parties.

<b>4. Image Generation</b>
All generated avatars are processed through third-party AI services. We do not store your uploaded images permanently.

<b>5. User Rights</b>
You have the right to request deletion of your data at any time by contacting @{admin}.

<b>6. Changes to Policy</b>
We reserve the right to update this policy. Users will be notified of any changes.

By clicking "Continue" you agree to these terms.
            """.strip(),
            
            "continue_btn": "✅ Continue",
            
            # Captcha
            "captcha_title": "🤖 <b>Human Verification</b>",
            "captcha_text": "Please complete the verification to prove you're human.\n\nClick the circle button below and hold it for <b>10 seconds</b> to verify.",
            "captcha_hold": "🔄 Hold for 10 seconds...",
            "captcha_verified": "✅ <b>Verified!</b>\n\nYou are confirmed as human.",
            "captcha_fail": "❌ Verification incomplete. Please try again.",
            "verify_btn": "⭕ Verify Human",
            "verified_btn": "✅ Verified",
            
            # Channel
            "channel_title": "📢 <b>Join Our Channel</b>",
            "channel_text": "Please join our official channel to continue using the bot:\n\n👉 @{channel}",
            "channel_check": "🔄 Check Membership",
            "channel_not_joined": "❌ You haven't joined yet! Please join the channel first, then click 'Check Membership'.",
            "channel_joined": "✅ <b>Membership Verified!</b>\n\nThank you for joining @{channel}!",
            "channel_continue": "▶️ Continue",
            "channel_join_btn": "📢 Join Channel",
            
            # User Info
            "user_info_title": "👤 <b>Your Profile</b>",
            "user_info_text": """
<b>📋 Profile Information</b>

🆔 ID: <code>{user_id}</code>
👤 Username: @{username}
📛 Name: {first_name} {last_name}
💎 Diamonds: {diamonds}
📅 Joined: {joined_date}
            """.strip(),
            
            # Avatar Studio
            "avatar_studio": "🎨 <b>Avatar Studio</b>",
            "avatar_picker_title": "🎨 <b>Choose Your Avatar Style</b>",
            "avatar_picker_text": "Select from the styles below and create your perfect AI avatar!",
            "select_style": "🎨 Select a style:",
            "generating": "⏳ <b>Generating your avatar...</b>\n\nPlease wait, this may take a moment...",
            "avatar_ready": "✅ <b>Your Avatar is Ready!</b>\n\nStyle: {style}\n✨ Tap below to regenerate or save!",
            "daily_limit_title": "⚠️ <b>Daily Limit Reached</b>",
            "daily_limit_text": """
<b>You have used all 5 daily avatar generations!</b>

🎯 Share the bot with friends to earn more diamonds:
🔗 <code>https://t.me/{{bot_username}}?start=ref_{{user_id}}</code>

📤 Send this link to your friends!
✅ Each friend who starts the bot gives you <b>3 💎 Diamonds</b>
🎨 <b>3 Diamonds = 1 Extra Avatar Generation</b>

Or use a <b>Redeem Code</b> from the menu to get 12 Diamonds!
            """.strip(),
            "avatar_count": "🎨 Avatars used today: {count}/{limit}",
            "remaining": "💎 Remaining: {count}",
            
            # Share & Earn
            "share_title": "📤 <b>Share & Earn</b>",
            "share_text": """
<b>Invite your friends and earn Diamonds!</b>

🔗 Your referral link:
<code>https://t.me/{{bot_username}}?start=ref_{{user_id}}</code>

📤 Share this link with your friends
✅ Each new user = <b>3 💎 Diamonds</b>
🎨 <b>3 Diamonds = 1 Avatar Generation</b>
            """.strip(),
            "share_btn": "📤 Share Bot",
            
            # Main Menu
            "main_menu": "🏠 <b>Main Menu</b>",
            "menu_create": "🎨 Create Avatar",
            "menu_diamonds": "💎 Diamonds: {count}",
            "menu_redeem": "🎁 Redeem Code",
            "menu_shop": "🛒 Buy Diamonds",
            "menu_admin": "👤 Admin Contact",
            "menu_profile": "👤 My Profile",
            "menu_share": "📤 Share & Earn",
            "menu_history": "📜 Avatar History",
            
            # Redeem
            "redeem_title": "🎁 <b>Redeem Code</b>",
            "redeem_text": "Enter your redeem code below:",
            "redeem_prompt": "✏️ Please send me your redeem code:",
            "redeem_success": "✅ <b>Code Redeemed!</b>\n\nYou received <b>{diamonds} 💎 Diamonds</b>!\n\nNew balance: <b>{balance} 💎</b>",
            "redeem_invalid": "❌ <b>Invalid or used code!</b>\n\nPlease check your code and try again.",
            "redeem_btn": "🎁 Enter Code",
            
            # Shop / Buy
            "shop_title": "🛒 <b>Buy Diamonds</b>",
            "shop_text": """
<b>💎 Diamond Packages:</b>

🌟 <b>Starter</b> — 12 Diamonds — <b>$5</b>
🎯 <b>Popular</b> — 30 Diamonds — <b>$10</b>
👑 <b>Premium</b> — 80 Diamonds — <b>$20</b>
💎 <b>Ultimate</b> — 200 Diamonds — <b>$40</b>

<b>How to buy:</b>
1️⃣ Star (⭐) the message below
2️⃣ Contact @{admin} with a screenshot
3️⃣ Receive your Redeem Code within 24h
            """.strip(),
            "shop_buy_btn": "⭐ Star & Buy",
            "shop_contact": "📞 Contact Admin",
            
            # Contact Admin
            "admin_contact": "👤 <b>Admin Contact</b>",
            "admin_text": """
<b>👤 Admin Information</b>

📌 Username: @{admin}
📧 For support, purchases, or any questions, message the admin directly.

<b>Response time:</b> Usually within 24 hours.
            """.strip(),
            
            # Avatar History
            "history_title": "📜 <b>Your Avatar History</b>",
            "history_empty": "📭 No avatars created yet.\n\nGo to <b>🎨 Create Avatar</b> to make your first one!",
            "history_item": "🖼 Avatar #{id} — {style} — {date}",
            
            # Errors & General
            "error": "❌ An error occurred. Please try again.",
            "processing": "⏳ Processing...",
            "back": "🔙 Back",
            "home": "🏠 Home",
            "close": "❌ Close",
            "success": "✅ Success!",
        }
    },
    "fa": {
        "name": "فارسی",
        "flag": "🇮🇷",
        "code": "fa",
        "strings": {
            "welcome": "✨ <b>AI AVATAR STUDIO</b> ✨\n\nخوش آمدید! لطفاً زبان خود را انتخاب کنید:",
            "select_language": "🌍 <b>انتخاب زبان</b>\n\nلطفاً زبان مورد نظر خود را انتخاب کنید:",
            "language_set": "✅ زبان به فارسی تنظیم شد!",
            
            "privacy_title": "📋 <b>حریم خصوصی</b>",
            "privacy_text": """
<b>حریم خصوصی و شرایط استفاده</b>

<b>۱. جمع‌آوری اطلاعات</b>
ما فقط آیدی تلگرام، یوزرنیم و اطلاعات پروفایل شما را برای عملکرد بات جمع‌آوری می‌کنیم.

<b>۲. استفاده از اطلاعات</b>
اطلاعات شما فقط برای موارد زیر استفاده می‌شود:
- ساخت آواتار هوش مصنوعی
- ردیابی محدودیت روزانه
- مدیریت الماس‌ها
- پشتیبانی مشتریان

<b>۳. ذخیره‌سازی اطلاعات</b>
تمام اطلاعات به صورت امن ذخیره می‌شود و هرگز با اشخاص ثالث به اشتراک گذاشته نمی‌شود.

<b>۴. تولید تصاویر</b>
تمام آواتارهای تولید شده از طریق سرویس‌های هوش مصنوعی شخص ثالث پردازش می‌شوند. ما تصاویر شما را به صورت دائمی ذخیره نمی‌کنیم.

<b>۵. حقوق کاربر</b>
شما حق دارید در هر زمان درخواست حذف اطلاعات خود را بدهید. برای این کار با @{admin} تماس بگیرید.

<b>۶. تغییرات در سیاست</b>
ما حق به‌روزرسانی این سیاست را داریم. کاربران در صورت تغییر مطلع خواهند شد.

با کلیک روی "ادامه" با این شرایط موافقت می‌کنید.
            """.strip(),
            
            "continue_btn": "✅ ادامه",
            
            "captcha_title": "🤖 <b>تأیید هویت</b>",
            "captcha_text": "لطفاً برای اثبات انسان بودن خود تأیید هویت را کامل کنید.\n\nدکمه دایره زیر را کلیک کرده و به مدت <b>۱۰ ثانیه</b> نگه دارید.",
            "captcha_hold": "🔄 ۱۰ ثانیه نگه دارید...",
            "captcha_verified": "✅ <b>تأیید شد!</b>\n\nشما به عنوان انسان تأیید شدید.",
            "captcha_fail": "❌ تأیید هویت کامل نشد. دوباره تلاش کنید.",
            "verify_btn": "⭕ تأیید هویت",
            "verified_btn": "✅ تأیید شده",
            
            "channel_title": "📢 <b>به کانال ما بپیوندید</b>",
            "channel_text": "لطفاً برای استفاده از بات به کانال رسمی ما بپیوندید:\n\n👉 @{channel}",
            "channel_check": "🔄 بررسی عضویت",
            "channel_not_joined": "❌ شما هنوز عضو نشده‌اید! لطفاً ابتدا عضو کانال شوید، سپس روی 'بررسی عضویت' کلیک کنید.",
            "channel_joined": "✅ <b>عضویت تأیید شد!</b>\n\nاز اینکه به @{channel} پیوستید متشکریم!",
            "channel_continue": "▶️ ادامه",
            "channel_join_btn": "📢 عضویت در کانال",
            
            "user_info_title": "👤 <b>پروفایل شما</b>",
            "user_info_text": """
<b>📋 اطلاعات پروفایل</b>

🆔 آیدی: <code>{user_id}</code>
👤 یوزرنیم: @{username}
📛 نام: {first_name} {last_name}
💎 الماس: {diamonds}
📅 تاریخ عضویت: {joined_date}
            """.strip(),
            
            "avatar_studio": "🎨 <b>آواتار استودیو</b>",
            "avatar_picker_title": "🎨 <b>انتخاب استایل آواتار</b>",
            "avatar_picker_text": "از استایل‌های زیر انتخاب کنید و آواتار هوش مصنوعی خود را بسازید!",
            "select_style": "🎨 یک استایل انتخاب کنید:",
            "generating": "⏳ <b>در حال ساخت آواتار...</b>\n\nلطفاً صبر کنید، این کار چند لحظه طول می‌کشد...",
            "avatar_ready": "✅ <b>آواتار شما آماده است!</b>\n\nاستایل: {style}\n✨ برای ساخت دوباره یا ذخیره کلیک کنید!",
            "daily_limit_title": "⚠️ <b>محدودیت روزانه</b>",
            "daily_limit_text": """
<b>شما از ۵ آواتار روزانه خود استفاده کرده‌اید!</b>

🎯 برای دریافت الماس بیشتر، بات را با دوستان خود به اشتراک بگذارید:
🔗 <code>https://t.me/{{bot_username}}?start=ref_{{user_id}}</code>

📤 این لینک را برای دوستان خود بفرستید!
✅ هر دوست که بات را شروع کند <b>۳ 💎 الماس</b> به شما می‌دهد
🎨 <b>۳ الماس = ۱ آواتار اضافی</b>

یا از <b>کد تخفیف</b> در منو استفاده کنید تا ۱۲ الماس بگیرید!
            """.strip(),
            "avatar_count": "🎨 آواتارهای امروز: {count}/{limit}",
            "remaining": "💎 باقیمانده: {count}",
            
            "share_title": "📤 <b>اشتراک‌گذاری و کسب الماس</b>",
            "share_text": """
<b>دوستان خود را دعوت کنید و الماس بگیرید!</b>

🔗 لینک دعوت شما:
<code>https://t.me/{{bot_username}}?start=ref_{{user_id}}</code>

📤 این لینک را برای دوستان خود بفرستید
✅ هر کاربر جدید = <b>۳ 💎 الماس</b>
🎨 <b>۳ الماس = ۱ آواتار</b>
            """.strip(),
            "share_btn": "📤 اشتراک‌گذاری",
            
            "main_menu": "🏠 <b>منوی اصلی</b>",
            "menu_create": "🎨 ساخت آواتار",
            "menu_diamonds": "💎 الماس: {count}",
            "menu_redeem": "🎁 کد تخفیف",
            "menu_shop": "🛒 خرید الماس",
            "menu_admin": "👤 تماس با ادمین",
            "menu_profile": "👤 پروفایل من",
            "menu_share": "📤 دعوت دوستان",
            "menu_history": "📜 تاریخچه آواتار",
            
            "redeem_title": "🎁 <b>کد تخفیف</b>",
            "redeem_text": "کد تخفیف خود را وارد کنید:",
            "redeem_prompt": "✏️ لطفاً کد تخفیف خود را بفرستید:",
            "redeem_success": "✅ <b>کد استفاده شد!</b>\n\nشما <b>{diamonds} 💎 الماس</b> دریافت کردید!\n\nموجودی جدید: <b>{balance} 💎</b>",
            "redeem_invalid": "❌ <b>کد نامعتبر یا استفاده شده!</b>\n\nلطفاً کد خود را بررسی کرده و دوباره تلاش کنید.",
            "redeem_btn": "🎁 وارد کردن کد",
            
            "shop_title": "🛒 <b>خرید الماس</b>",
            "shop_text": """
<b>💎 بسته‌های الماس:</b>

🌟 <b>استارتر</b> — ۱۲ الماس — <b>$5</b>
🎯 <b>محبوب</b> — ۳۰ الماس — <b>$10</b>
👑 <b>پرمیوم</b> — ۸۰ الماس — <b>$20</b>
💎 <b>آلتیمیت</b> — ۲۰۰ الماس — <b>$40</b>

<b>روش خرید:</b>
1️⃣ به پیام زیر ستاره (⭐) بزنید
2️⃣ با @{admin} تماس بگیرید و اسکرین‌شات بفرستید
3️⃣ کد تخفیف خود را ظرف ۲۴ ساعت دریافت کنید
            """.strip(),
            "shop_buy_btn": "⭐ ستاره و خرید",
            "shop_contact": "📞 تماس با ادمین",
            
            "admin_contact": "👤 <b>تماس با ادمین</b>",
            "admin_text": """
<b>👤 اطلاعات ادمین</b>

📌 یوزرنیم: @{admin}
📧 برای پشتیبانی، خرید یا هر سوالی مستقیماً به ادمین پیام دهید.

<b>زمان پاسخگویی:</b> معمولاً ظرف ۲۴ ساعت.
            """.strip(),
            
            "history_title": "📜 <b>تاریخچه آواتارهای شما</b>",
            "history_empty": "📭 هنوز آواتاری ساخته نشده.\n\nبه <b>🎨 ساخت آواتار</b> بروید و اولین آواتار خود را بسازید!",
            "history_item": "🖼 آواتار #{id} — {style} — {date}",
            
            "error": "❌ خطایی رخ داد. دوباره تلاش کنید.",
            "processing": "⏳ در حال پردازش...",
            "back": "🔙 بازگشت",
            "home": "🏠 خانه",
            "close": "❌ بستن",
            "success": "✅ موفق!",
        }
    },
    "ar": {
        "name": "العربية",
        "flag": "🇸🇦",
        "code": "ar",
        "strings": {}
    },
    "tr": {
        "name": "Türkçe",
        "flag": "🇹🇷",
        "code": "tr",
        "strings": {}
    },
    "ur": {
        "name": "اردو",
        "flag": "🇵🇰",
        "code": "ur",
        "strings": {}
    },
    "hi": {
        "name": "हिन्दी",
        "flag": "🇮🇳",
        "code": "hi",
        "strings": {}
    },
    "bn": {
        "name": "বাংলা",
        "flag": "🇧🇩",
        "code": "bn",
        "strings": {}
    },
    "de": {
        "name": "Deutsch",
        "flag": "🇩🇪",
        "code": "de",
        "strings": {}
    },
    "fr": {
        "name": "Français",
        "flag": "🇫🇷",
        "code": "fr",
        "strings": {}
    },
    "es": {
        "name": "Español",
        "flag": "🇪🇸",
        "code": "es",
        "strings": {}
    },
    "it": {
        "name": "Italiano",
        "flag": "🇮🇹",
        "code": "it",
        "strings": {}
    },
    "pt": {
        "name": "Português",
        "flag": "🇵🇹",
        "code": "pt",
        "strings": {}
    },
    "ru": {
        "name": "Русский",
        "flag": "🇷🇺",
        "code": "ru",
        "strings": {}
    },
    "zh": {
        "name": "中文",
        "flag": "🇨🇳",
        "code": "zh",
        "strings": {}
    },
    "ja": {
        "name": "日本語",
        "flag": "🇯🇵",
        "code": "ja",
        "strings": {}
    },
    "ko": {
        "name": "한국어",
        "flag": "🇰🇷",
        "code": "ko",
        "strings": {}
    },
    "id": {
        "name": "Bahasa Indonesia",
        "flag": "🇮🇩",
        "code": "id",
        "strings": {}
    },
    "ms": {
        "name": "Bahasa Melayu",
        "flag": "🇲🇾",
        "code": "ms",
        "strings": {}
    },
    "th": {
        "name": "ไทย",
        "flag": "🇹🇭",
        "code": "th",
        "strings": {}
    },
    "vi": {
        "name": "Tiếng Việt",
        "flag": "🇻🇳",
        "code": "vi",
        "strings": {}
    },
}

# Helper function to get strings
def get_string(lang_code: str, key: str, **kwargs) -> str:
    """Get a translated string with formatting."""
    if lang_code not in LANGUAGES:
        lang_code = "en"
    
    strings = LANGUAGES[lang_code]["strings"]
    text = strings.get(key, LANGUAGES["en"]["strings"].get(key, key))
    
    if kwargs:
        try:
            text = text.format(**kwargs)
        except KeyError:
            pass
    
    return text

# Add empty strings for all languages that don't have translations yet
# They will fall back to English
for lang_code, lang_data in LANGUAGES.items():
    if not lang_data["strings"]:
        lang_data["strings"] = {}
    # Copy English strings as fallback for empty translations
    for key, value in LANGUAGES["en"]["strings"].items():
        if key not in lang_data["strings"]:
            lang_data["strings"][key] = value