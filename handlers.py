import asyncio
import random
import time
import json
from datetime import datetime, date
from aiogram import Router, F
from aiogram.filters import Command, CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import (
    Message, CallbackQuery, InlineKeyboardMarkup, 
    InlineKeyboardButton, WebAppInfo, ChatMemberUpdated
)
from aiogram.enums import ChatMemberStatus

from config import BOT_TOKEN, CHANNEL_USERNAME, ADMIN_USERNAME, ADMIN_ID
from database import db
from languages import LANGUAGES, get_string
from keyboards import *
from html_templates import AVATAR_PICKER_HTML, LIMIT_REACHED_HTML

router = Router()


# ============== States ==============
class Registration(StatesGroup):
    language = State()
    privacy = State()
    captcha = State()
    captcha_holding = State()
    channel = State()
    complete = State()

class AvatarCreation(StatesGroup):
    selecting_style = State()
    generating = State()

class RedeemCode(StatesGroup):
    waiting_code = State()


# ============== START COMMAND ==============
@router.message(CommandStart())
async def cmd_start(message: Message, state: FSMContext):
    user_id = message.from_user.id
    username = message.from_user.username or ""
    first_name = message.from_user.first_name or ""
    last_name = message.from_user.last_name or ""
    
    # Create user if not exists
    user = db.get_user(user_id)
    if not user:
        db.create_user(user_id, username, first_name, last_name)
    
    # Check if user has completed registration
    user = db.get_user(user_id)
    lang_code = user["language"] if user else "en"
    
    # Check if user completed full registration
    user_data = await state.get_data()
    registration_complete = user_data.get("registered", False)
    
    if user and user["language"] and registration_complete:
        # User already registered, show main menu
        diamonds = db.get_diamonds(user_id)
        await message.answer(
            get_string(lang_code, "main_menu"),
            reply_markup=main_menu_keyboard(lang_code, diamonds)
        )
        return
    
    # Step 1: Show language selection
    await show_language_selection(message)


async def show_language_selection(message: Message):
    """Show 20 languages"""
    text = "🌍 <b>Welcome to AI Avatar Studio!</b>\n\nPlease select your language / يرجى اختيار اللغة / لطفاً زبان خود را انتخاب کنید:"
    
    builder = InlineKeyboardBuilder()
    
    # Add all 20 languages in organized rows
    lang_list = [
        ("🇬🇧 English", "en"), ("🇮🇷 فارسی", "fa"), ("🇸🇦 العربية", "ar"), ("🇹🇷 Türkçe", "tr"), ("🇵🇰 اردو", "ur"),
        ("🇮🇳 हिन्दी", "hi"), ("🇧🇩 বাংলা", "bn"), ("🇩🇪 Deutsch", "de"), ("🇫🇷 Français", "fr"), ("🇪🇸 Español", "es"),
        ("🇮🇹 Italiano", "it"), ("🇵🇹 Português", "pt"), ("🇷🇺 Русский", "ru"), ("🇨🇳 中文", "zh"), ("🇯🇵 日本語", "ja"),
        ("🇰🇷 한국어", "ko"), ("🇮🇩 Bahasa Indonesia", "id"), ("🇲🇾 Bahasa Melayu", "ms"), ("🇹🇭 ไทย", "th"), ("🇻🇳 Tiếng Việt", "vi"),
    ]
    
    for text, code in lang_list:
        builder.button(text=text, callback_data=f"lang:{code}")
    
    builder.adjust(2, 2, 2, 2, 2, 2, 2, 2, 2, 2)
    
    await message.answer(text, reply_markup=builder.as_markup())


# ============== LANGUAGE SELECTION ==============
@router.callback_query(F.data.startswith("lang:"))
async def process_language(callback: CallbackQuery, state: FSMContext):
    lang_code = callback.data.split(":")[1]
    user_id = callback.from_user.id
    
    # Save language
    db.update_user_language(user_id, lang_code)
    await state.update_data(lang=lang_code)
    
    await callback.answer(get_string(lang_code, "language_set"))
    
    # Step 2: Show Privacy Policy
    await show_privacy(callback.message, lang_code)


async def show_privacy(message: Message, lang_code: str):
    """Show privacy policy"""
    from config import ADMIN_USERNAME
    text = get_string(lang_code, "privacy_text", admin=ADMIN_USERNAME)
    
    await message.edit_text(
        f"<b>📋 Privacy Policy & Terms</b>\n\n{text}",
        reply_markup=privacy_keyboard(lang_code),
        parse_mode="HTML"
    )


# ============== PRIVACY ==============
@router.callback_query(F.data == "privacy_accepted")
async def privacy_accepted(callback: CallbackQuery, state: FSMContext):
    user_id = callback.from_user.id
    data = await state.get_data()
    lang_code = data.get("lang", "en")
    
    await callback.answer("✅")
    
    # Step 3: Show Captcha
    await show_captcha(callback.message, lang_code)


# ============== CAPTCHA ==============
async def show_captcha(message: Message, lang_code: str):
    """Show captcha with verification button"""
    text = get_string(lang_code, "captcha_text")
    
    await message.edit_text(
        f"🤖 <b>Human Verification</b>\n\n{text}",
        reply_markup=captcha_keyboard(lang_code),
        parse_mode="HTML"
    )


@router.callback_query(F.data == "start_captcha")
async def start_captcha(callback: CallbackQuery, state: FSMContext):
    user_id = callback.from_user.id
    data = await state.get_data()
    lang_code = data.get("lang", "en")
    
    # Create captcha challenge: need to hold for 10 seconds
    captcha_id = random.randint(100000, 999999)
    target_time = time.time() + 10  # 10 seconds
    
    await state.update_data(
        captcha_id=captcha_id,
        captcha_target=target_time,
        captcha_started=time.time()
    )
    
    # Show circular progress button
    builder = InlineKeyboardBuilder()
    builder.button(
        text="⏳ Hold 10s... (0%)",
        callback_data=f"captcha_hold:{captcha_id}"
    )
    
    await callback.message.edit_text(
        f"🤖 <b>Human Verification</b>\n\n"
        f"Click and <b>HOLD</b> the button below for <b>10 seconds</b>\n\n"
        f"⏱️ Hold time: 0/10 seconds",
        reply_markup=builder.as_markup(),
        parse_mode="HTML"
    )
    
    await callback.answer()


@router.callback_query(F.data.startswith("captcha_hold:"))
async def captcha_hold(callback: CallbackQuery, state: FSMContext):
    user_id = callback.from_user.id
    data = await state.get_data()
    lang_code = data.get("lang", "en")
    
    captcha_id = int(callback.data.split(":")[1])
    stored_id = data.get("captcha_id")
    
    if captcha_id != stored_id:
        await callback.answer("❌ Invalid! Please start again.")
        return
    
    started = data.get("captcha_started", time.time())
    elapsed = time.time() - started
    remaining = max(0, 10 - elapsed)
    
    if elapsed >= 10:
        # CAPTCHA PASSED!
        await state.update_data(captcha_done=True)
        
        # Show user info after verification
        await show_user_info_after_captcha(callback.message, lang_code, user_id, data)
        await callback.answer("✅ Verified!")
        return
    
    # Show progress
    progress = min(100, int((elapsed / 10) * 100))
    bar_len = 10
    filled = int((progress / 100) * bar_len)
    bar = "●" * filled + "○" * (bar_len - filled)
    
    builder = InlineKeyboardBuilder()
    builder.button(
        text=f"⭕ {progress}% [{bar}]",
        callback_data=f"captcha_hold:{captcha_id}"
    )
    
    try:
        await callback.message.edit_text(
            f"🤖 <b>Human Verification</b>\n\n"
            f"Keep holding the button...\n\n"
            f"⏱️ {elapsed:.1f}/10 seconds\n"
            f"{'🟢' if progress > 50 else '🟡' if progress > 25 else '🔴'} Progress: {progress}%",
            reply_markup=builder.as_markup(),
            parse_mode="HTML"
        )
    except:
        pass
    
    await callback.answer(f"⏳ {progress}% - Keep holding...", show_alert=False)


async def show_user_info_after_captcha(message: Message, lang_code: str, user_id: int, data: dict):
    """Show user info after captcha verification"""
    from config import CHANNEL_USERNAME
    
    user = db.get_user(user_id)
    if not user:
        user = {"user_id": user_id, "username": "", "first_name": "", "last_name": "", "diamonds": 0, "joined_date": datetime.now().isoformat()}
    
    username = user.get("username", "") or ""
    first_name = user.get("first_name", "") or ""
    last_name = user.get("last_name", "") or ""
    diamonds = user.get("diamonds", 0)
    joined = user.get("joined_date", datetime.now().isoformat())[:10]
    
    joined_date_formatted = joined
    
    text = f"""
✅ <b>Human Verified!</b>

━━━━━━━━━━━━━━━
👤 <b>Your Profile:</b>
━━━━━━━━━━━━━━━

🆔 <b>ID:</b> <code>{user_id}</code>
👤 <b>Username:</b> @{username}
📛 <b>Name:</b> {first_name} {last_name}
💎 <b>Diamonds:</b> {diamonds}
📅 <b>Joined:</b> {joined_date_formatted}
━━━━━━━━━━━━━━━

▶️ <b>Next step:</b> Join our channel to continue!
    """.strip()
    
    builder = InlineKeyboardBuilder()
    builder.button(text="▶️ Continue", callback_data="after_captcha_continue")
    
    await message.edit_text(text, reply_markup=builder.as_markup(), parse_mode="HTML")


@router.callback_query(F.data == "after_captcha_continue")
async def after_captcha(callback: CallbackQuery, state: FSMContext):
    user_id = callback.from_user.id
    data = await state.get_data()
    lang_code = data.get("lang", "en")
    
    # Step 4: Show channel join
    await show_channel_join(callback.message, lang_code)


# ============== CHANNEL JOIN ==============
async def show_channel_join(message: Message, lang_code: str):
    """Show channel join page"""
    text = get_string(lang_code, "channel_text", channel=CHANNEL_USERNAME)
    
    await message.edit_text(
        f"📢 <b>Join Our Channel</b>\n\n{text}",
        reply_markup=channel_keyboard(lang_code),
        parse_mode="HTML"
    )


@router.callback_query(F.data == "check_channel")
async def check_channel_subscription(callback: CallbackQuery, state: FSMContext):
    user_id = callback.from_user.id
    data = await state.get_data()
    lang_code = data.get("lang", "en")
    
    is_subscribed = await check_subscription(user_id)
    
    if is_subscribed:
        await callback.answer("✅ " + get_string(lang_code, "success"))
        
        text = get_string(lang_code, "channel_joined", channel=CHANNEL_USERNAME)
        await callback.message.edit_text(
            text,
            reply_markup=channel_continue_keyboard(lang_code),
            parse_mode="HTML"
        )
    else:
        await callback.answer(
            get_string(lang_code, "channel_not_joined"),
            show_alert=True
        )


@router.callback_query(F.data == "channel_verified")
async def channel_verified(callback: CallbackQuery, state: FSMContext):
    user_id = callback.from_user.id
    data = await state.get_data()
    lang_code = data.get("lang", "en")
    
    # Registration complete!
    await state.update_data(registered=True)
    
    # Give welcome diamonds
    diamonds = db.get_diamonds(user_id)
    
    # Show main menu
    await callback.message.edit_text(
        get_string(lang_code, "main_menu"),
        reply_markup=main_menu_keyboard(lang_code, diamonds),
        parse_mode="HTML"
    )
    
    await callback.answer()


async def check_subscription(user_id: int) -> bool:
    """Check if user is subscribed to channel"""
    from main import bot
    
    try:
        chat_member = await bot.get_chat_member(
            chat_id=f"@{CHANNEL_USERNAME}",
            user_id=user_id
        )
        
        status = chat_member.status
        
        # Check if user is member, admin, or creator
        if status in [ChatMemberStatus.MEMBER, ChatMemberStatus.ADMINISTRATOR, ChatMemberStatus.CREATOR]:
            return True
        
        return False
    except Exception as e:
        print(f"Error checking subscription: {e}")
        return False


# ============== MAIN MENU HANDLERS ==============
@router.callback_query(F.data == "main_menu")
async def go_to_main_menu(callback: CallbackQuery, state: FSMContext):
    user_id = callback.from_user.id
    data = await state.get_data()
    lang_code = data.get("lang", "en") or db.get_user(user_id).get("language", "en")
    
    diamonds = db.get_diamonds(user_id)
    
    await callback.message.edit_text(
        get_string(lang_code, "main_menu"),
        reply_markup=main_menu_keyboard(lang_code, diamonds),
        parse_mode="HTML"
    )
    await callback.answer()


# ============== CREATE AVATAR ==============
@router.callback_query(F.data == "menu_create")
async def start_avatar_creation(callback: CallbackQuery, state: FSMContext):
    user_id = callback.from_user.id
    data = await state.get_data()
    lang_code = data.get("lang", "en") or db.get_user(user_id).get("language", "en")
    
    # Check daily limit
    daily_count = db.get_daily_count(user_id)
    if daily_count >= 5:
        # Show limit reached page
        await show_limit_reached(callback, user_id, lang_code)
        return
    
    # Show avatar picker via WebApp
    await show_avatar_picker_webapp(callback, user_id, lang_code)


async def show_avatar_picker_webapp(callback: CallbackQuery, user_id: int, lang_code: str):
    """Open WebApp for avatar picking with animation"""
    from main import bot
    
    daily_count = db.get_daily_count(user_id)
    diamonds = db.get_diamonds(user_id)
    
    # Create WebApp with inline keyboard
    web_app_url = "https://your-domain.com/avatar-picker"  # Replace with your actual URL
    
    # For now, we'll use an inline keyboard approach with style selection
    await callback.message.edit_text(
        f"🎨 <b>Avatar Studio</b>\n\n"
        f"{get_string(lang_code, 'avatar_count', count=daily_count, limit=5)}\n"
        f"💎 Diamonds: {diamonds}\n\n"
        f"{get_string(lang_code, 'select_style')}",
        reply_markup=avatar_style_keyboard(lang_code),
        parse_mode="HTML"
    )
    await callback.answer()


@router.callback_query(F.data.startswith("style:"))
async def select_avatar_style(callback: CallbackQuery, state: FSMContext):
    user_id = callback.from_user.id
    style = callback.data.split(":")[1]
    data = await state.get_data()
    lang_code = data.get("lang", "en") or db.get_user(user_id).get("language", "en")
    
    # Check daily limit again
    daily_count = db.get_daily_count(user_id)
    if daily_count >= 5:
        await show_limit_reached(callback, user_id, lang_code)
        return
    
    # Save selected style
    await state.update_data(selected_style=style)
    
    # Show generating message
    await callback.message.edit_text(
        f"⏳ <b>Generating your avatar...</b>\n\n"
        f"Style: <b>{style}</b>\n"
        f"Please wait, this may take a moment...",
        parse_mode="HTML"
    )
    
    # Simulate generation (in production, this would call the AI API)
    await callback.answer()
    
    # Here you would call your AI generation API
    # For demo, we'll simulate success after 3 seconds
    await asyncio.sleep(3)
    
    # Increment daily count
    new_count = db.increment_daily_count(user_id)
    remaining = 5 - new_count
    
    # Save avatar to history
    avatar_url = f"https://example.com/avatars/{user_id}_{style}_{int(time.time())}.jpg"
    db.add_avatar(user_id, avatar_url, style)
    
    # Show success
    builder = InlineKeyboardBuilder()
    builder.button(text="🔄 Regenerate", callback_data=f"regenerate:{style}")
    builder.button(text="💾 Save", callback_data="save_avatar")
    builder.button(text="🏠 Home", callback_data="main_menu")
    builder.adjust(2, 1)
    
    await callback.message.edit_text(
        f"✅ <b>Avatar Created!</b>\n\n"
        f"🎨 Style: <b>{style}</b>\n"
        f"📊 Today: {new_count}/5\n"
        f"💎 Remaining: {remaining} free generations",
        reply_markup=builder.as_markup(),
        parse_mode="HTML"
    )


async def show_limit_reached(callback: CallbackQuery, user_id: int, lang_code: str):
    """Show daily limit reached page"""
    from config import ADMIN_USERNAME
    from main import bot
    
    diamonds = db.get_diamonds(user_id)
    bot_info = await bot.get_me()
    bot_username = bot_info.username
    
    text = get_string(lang_code, "daily_limit_text", 
                      bot_username=bot_username, 
                      user_id=user_id)
    
    builder = InlineKeyboardBuilder()
    builder.button(
        text="📤 Share with Friends",
        url=f"https://t.me/share/url?url=https://t.me/{bot_username}?start=ref_{user_id}"
    )
    builder.button(text="🎁 Use Redeem Code", callback_data="menu_redeem")
    builder.button(text="🛒 Buy Diamonds", callback_data="menu_shop")
    builder.button(text="🏠 Home", callback_data="main_menu")
    builder.adjust(1)
    
    await callback.message.edit_text(
        text,
        reply_markup=builder.as_markup(),
        parse_mode="HTML"
    )
    await callback.answer()


@router.callback_query(F.data.startswith("regenerate:"))
async def regenerate_avatar(callback: CallbackQuery, state: FSMContext):
    user_id = callback.from_user.id
    style = callback.data.split(":")[1]
    data = await state.get_data()
    lang_code = data.get("lang", "en") or db.get_user(user_id).get("language", "en")
    
    # Check daily limit
    daily_count = db.get_daily_count(user_id)
    if daily_count >= 5:
        await show_limit_reached(callback, user_id, lang_code)
        return
    
    await callback.answer("🔄 Regenerating...")
    
    # Simulate regeneration
    await asyncio.sleep(2)
    
    new_count = db.increment_daily_count(user_id)
    
    builder = InlineKeyboardBuilder()
    builder.button(text="🔄 Regenerate", callback_data=f"regenerate:{style}")
    builder.button(text="💾 Save", callback_data="save_avatar")
    builder.button(text="🏠 Home", callback_data="main_menu")
    builder.adjust(2, 1)
    
    await callback.message.edit_text(
        f"✅ <b>Avatar Regenerated!</b>\n\n"
        f"🎨 Style: <b>{style}</b>\n"
        f"📊 Today: {new_count}/5\n"
        f"💎 Remaining: {5 - new_count} free generations",
        reply_markup=builder.as_markup(),
        parse_mode="HTML"
    )


# ============== DIAMONDS ==============
@router.callback_query(F.data == "menu_diamonds")
async def show_diamonds(callback: CallbackQuery, state: FSMContext):
    user_id = callback.from_user.id
    data = await state.get_data()
    lang_code = data.get("lang", "en") or db.get_user(user_id).get("language", "en")
    
    diamonds = db.get_diamonds(user_id)
    daily_count = db.get_daily_count(user_id)
    
    text = f"""
💎 <b>Your Diamonds</b>

━━━━━━━━━━━━━━━
💰 Balance: <b>{diamonds} 💎 Diamonds</b>
━━━━━━━━━━━━━━━

🎨 Today's usage: {daily_count}/5

<b>How to earn Diamonds:</b>
📤 Share bot link → <b>+3 💎</b> per friend
🎁 Use Redeem Code → <b>+12 💎</b>
🛒 Buy Diamonds → Various packages

<b>💎 3 Diamonds = 1 Extra Avatar</b>
    """.strip()
    
    builder = InlineKeyboardBuilder()
    builder.button(text="📤 Share & Earn", callback_data="menu_share")
    builder.button(text="🎁 Redeem Code", callback_data="menu_redeem")
    builder.button(text="🛒 Buy Diamonds", callback_data="menu_shop")
    builder.button(text="🏠 Home", callback_data="main_menu")
    builder.adjust(1)
    
    await callback.message.edit_text(text, reply_markup=builder.as_markup(), parse_mode="HTML")
    await callback.answer()


# ============== REDEEM CODE ==============
@router.callback_query(F.data == "menu_redeem")
async def redeem_code_start(callback: CallbackQuery, state: FSMContext):
    user_id = callback.from_user.id
    data = await state.get_data()
    lang_code = data.get("lang", "en") or db.get_user(user_id).get("language", "en")
    
    await state.set_state(RedeemCode.waiting_code)
    
    text = get_string(lang_code, "redeem_text")
    
    builder = InlineKeyboardBuilder()
    builder.button(text=get_string(lang_code, "back"), callback_data="main_menu")
    
    await callback.message.edit_text(
        f"🎁 <b>{get_string(lang_code, 'redeem_title')}</b>\n\n{text}\n\n"
        f"✏️ Please send me your <b>Redeem Code</b>:",
        reply_markup=builder.as_markup(),
        parse_mode="HTML"
    )
    await callback.answer()


@router.message(RedeemCode.waiting_code)
async def process_redeem_code(message: Message, state: FSMContext):
    user_id = message.from_user.id
    code = message.text.strip().upper()
    data = await state.get_data()
    lang_code = data.get("lang", "en") or db.get_user(user_id).get("language", "en")
    
    # Try to use the code
    result = db.use_redeem_code(code, user_id)
    
    if result:
        # Success
        new_balance = db.get_diamonds(user_id)
        await message.answer(
            get_string(lang_code, "redeem_success", diamonds=result, balance=new_balance),
            reply_markup=main_menu_keyboard(lang_code, new_balance),
            parse_mode="HTML"
        )
        await state.clear()
    else:
        # Check if code exists but used
        if db.is_code_used(code):
            await message.answer(
                f"❌ <b>Code Already Used!</b>\n\n"
                f"This code has already been redeemed.",
                parse_mode="HTML"
            )
        else:
            await message.answer(
                get_string(lang_code, "redeem_invalid"),
                parse_mode="HTML"
            )


# ============== SHOP ==============
@router.callback_query(F.data == "menu_shop")
async def show_shop(callback: CallbackQuery, state: FSMContext):
    user_id = callback.from_user.id
    data = await state.get_data()
    lang_code = data.get("lang", "en") or db.get_user(user_id).get("language", "en")
    
    text = get_string(lang_code, "shop_text", admin=ADMIN_USERNAME)
    
    await callback.message.edit_text(
        f"🛒 <b>{get_string(lang_code, 'shop_title')}</b>\n\n{text}",
        reply_markup=shop_keyboard(lang_code),
        parse_mode="HTML"
    )
    await callback.answer()


@router.callback_query(F.data == "shop_star")
async def shop_star(callback: CallbackQuery, state: FSMContext):
    user_id = callback.from_user.id
    data = await state.get_data()
    lang_code = data.get("lang", "en") or db.get_user(user_id).get("language", "en")
    
    # Ask user to star the message and contact admin
    text = f"""
⭐ <b>How to Buy Diamonds:</b>

1️⃣ <b>Star (⭐)</b> this message by tapping the star icon below
2️⃣ Take a <b>screenshot</b> of this page
3️⃣ <b>Contact @{ADMIN_USERNAME}</b> with the screenshot
4️⃣ You'll receive your <b>Redeem Code</b> within 24h

━━━━━━━━━━━━━━━
💎 <b>Packages:</b>
🌟 12 💎 — $5
🎯 30 💎 — $10
👑 80 💎 — $20
💎 200 💎 — $40
━━━━━━━━━━━━━━━

👇 Tap the star button below!
    """.strip()
    
    # In Telegram, we can't force star from bot directly
    # So we direct them to contact admin
    
    await callback.message.edit_text(
        text,
        reply_markup=shop_keyboard(lang_code),
        parse_mode="HTML"
    )
    await callback.answer("📞 Contact admin to purchase!")


# ============== ADMIN CONTACT ==============
@router.callback_query(F.data == "menu_admin")
async def admin_contact(callback: CallbackQuery, state: FSMContext):
    user_id = callback.from_user.id
    data = await state.get_data()
    lang_code = data.get("lang", "en") or db.get_user(user_id).get("language", "en")
    
    text = get_string(lang_code, "admin_text", admin=ADMIN_USERNAME)
    
    await callback.message.edit_text(
        text,
        reply_markup=admin_contact_keyboard(lang_code),
        parse_mode="HTML"
    )
    await callback.answer()


# ============== PROFILE ==============
@router.callback_query(F.data == "menu_profile")
async def show_profile(callback: CallbackQuery, state: FSMContext):
    user_id = callback.from_user.id
    data = await state.get_data()
    lang_code = data.get("lang", "en") or db.get_user(user_id).get("language", "en")
    
    user = db.get_user(user_id)
    if not user:
        await callback.answer("❌ User not found!")
        return
    
    diamonds = user.get("diamonds", 0)
    username = user.get("username", "") or ""
    first_name = user.get("first_name", "") or ""
    last_name = user.get("last_name", "") or ""
    joined = user.get("joined_date", datetime.now().isoformat())[:10]
    total_earned = user.get("total_diamonds_earned", 0)
    
    text = f"""
👤 <b>Your Profile</b>

━━━━━━━━━━━━━━━
🆔 <b>ID:</b> <code>{user_id}</code>
👤 <b>Username:</b> @{username}
📛 <b>Name:</b> {first_name} {last_name}
💎 <b>Diamonds:</b> {diamonds}
🏆 <b>Total Earned:</b> {total_earned} 💎
📅 <b>Joined:</b> {joined}
🌍 <b>Language:</b> {lang_code}
━━━━━━━━━━━━━━━
    """.strip()
    
    builder = InlineKeyboardBuilder()
    builder.button(text="📤 Share & Earn", callback_data="menu_share")
    builder.button(text="🏠 Home", callback_data="main_menu")
    builder.adjust(1)
    
    await callback.message.edit_text(text, reply_markup=builder.as_markup(), parse_mode="HTML")
    await callback.answer()


# ============== SHARE & EARN ==============
@router.callback_query(F.data == "menu_share")
async def share_earn(callback: CallbackQuery, state: FSMContext):
    user_id = callback.from_user.id
    data = await state.get_data()
    lang_code = data.get("lang", "en") or db.get_user(user_id).get("language", "en")
    
    from main import bot
    bot_info = await bot.get_me()
    bot_username = bot_info.username
    
    share_url = f"https://t.me/{bot_username}?start=ref_{user_id}"
    
    text = f"""
📤 <b>Share & Earn Diamonds</b>

━━━━━━━━━━━━━━━
🔗 <b>Your referral link:</b>
<code>{share_url}</code>
━━━━━━━━━━━━━━━

<b>How it works:</b>
✅ Send this link to your friends
✅ Each friend who starts the bot = <b>+3 💎</b>
🎨 <b>3 Diamonds = 1 Free Avatar</b>

<b>💡 Tip:</b> Share in groups and on social media!
    """.strip()
    
    builder = InlineKeyboardBuilder()
    builder.button(
        text="📤 Share Link",
        url=f"https://t.me/share/url?url={share_url}&text=🎨%20Create%20amazing%20AI%20avatars%3A"
    )
    builder.button(text="📋 Copy Link", callback_data=f"copy_link:{share_url}")
    builder.button(text="🏠 Home", callback_data="main_menu")
    builder.adjust(1)
    
    await callback.message.edit_text(text, reply_markup=builder.as_markup(), parse_mode="HTML")
    await callback.answer()


@router.callback_query(F.data.startswith("copy_link:"))
async def copy_link(callback: CallbackQuery):
    link = callback.data.split(":", 1)[1]
    await callback.answer(f"✅ Link copied!\n{link}", show_alert=True)


# ============== HISTORY ==============
@router.callback_query(F.data == "menu_history")
async def show_history(callback: CallbackQuery, state: FSMContext):
    user_id = callback.from_user.id
    data = await state.get_data()
    lang_code = data.get("lang", "en") or db.get_user(user_id).get("language", "en")
    
    avatars = db.get_user_avatars(user_id, limit=10)
    
    if not avatars:
        await callback.message.edit_text(
            get_string(lang_code, "history_empty"),
            reply_markup=back_keyboard(lang_code),
            parse_mode="HTML"
        )
        await callback.answer()
        return
    
    text = f"📜 <b>{get_string(lang_code, 'history_title')}</b>\n\n"
    
    for i, av in enumerate(avatars[:10], 1):
        created = av.get("created_at", "")[:10]
        style = av.get("style", "unknown")
        text += f"{i}. 🖼 {style} — {created}\n"
    
    builder = InlineKeyboardBuilder()
    builder.button(text="🎨 Create New", callback_data="menu_create")
    builder.button(text="🏠 Home", callback_data="main_menu")
    builder.adjust(1)
    
    await callback.message.edit_text(text, reply_markup=builder.as_markup(), parse_mode="HTML")
    await callback.answer()


@router.callback_query(F.data == "save_avatar")
async def save_avatar(callback: CallbackQuery):
    await callback.answer("✅ Avatar saved to your profile!")