from aiogram.utils.keyboard import InlineKeyboardBuilder, ReplyKeyboardBuilder
from aiogram import types
from config import CHANNEL_USERNAME, ADMIN_USERNAME


def language_keyboard():
    """Keyboard with 20 languages (4 rows of 5)"""
    from languages import LANGUAGES
    builder = InlineKeyboardBuilder()
    
    # Sort languages
    sorted_langs = sorted(LANGUAGES.items(), key=lambda x: x[1]["name"])
    
    for code, lang_data in sorted_langs:
        builder.button(
            text=f"{lang_data['flag']} {lang_data['name']}",
            callback_data=f"lang:{code}"
        )
    
    builder.adjust(2, 2, 2, 2, 2, 2, 2, 2, 2, 2)
    return builder.as_markup()


def privacy_keyboard(lang_code: str):
    """Continue button after privacy policy"""
    from languages import get_string
    builder = InlineKeyboardBuilder()
    builder.button(
        text=get_string(lang_code, "continue_btn"),
        callback_data="privacy_accepted"
    )
    return builder.as_markup()


def captcha_keyboard(lang_code: str):
    """Captcha verification button"""
    from languages import get_string
    builder = InlineKeyboardBuilder()
    builder.button(
        text=get_string(lang_code, "verify_btn"),
        callback_data="start_captcha"
    )
    return builder.as_markup()


def channel_keyboard(lang_code: str):
    """Channel join + check membership"""
    from languages import get_string
    builder = InlineKeyboardBuilder()
    builder.button(
        text=get_string(lang_code, "channel_join_btn"),
        url=f"https://t.me/{CHANNEL_USERNAME}"
    )
    builder.button(
        text=get_string(lang_code, "channel_check"),
        callback_data="check_channel"
    )
    builder.adjust(1)
    return builder.as_markup()


def channel_continue_keyboard(lang_code: str):
    """Continue button after channel verified"""
    from languages import get_string
    builder = InlineKeyboardBuilder()
    builder.button(
        text=get_string(lang_code, "channel_continue"),
        callback_data="channel_verified"
    )
    return builder.as_markup()


def main_menu_keyboard(lang_code: str, diamonds: int = 0):
    """Main menu keyboard"""
    from languages import get_string
    builder = InlineKeyboardBuilder()
    
    builder.button(text=get_string(lang_code, "menu_create"), callback_data="menu_create")
    builder.button(text=get_string(lang_code, "menu_diamonds").format(count=diamonds), callback_data="menu_diamonds")
    builder.button(text=get_string(lang_code, "menu_redeem"), callback_data="menu_redeem")
    builder.button(text=get_string(lang_code, "menu_shop"), callback_data="menu_shop")
    builder.button(text=get_string(lang_code, "menu_admin"), callback_data="menu_admin")
    builder.button(text=get_string(lang_code, "menu_profile"), callback_data="menu_profile")
    builder.button(text=get_string(lang_code, "menu_share"), callback_data="menu_share")
    builder.button(text=get_string(lang_code, "menu_history"), callback_data="menu_history")
    
    builder.adjust(2, 2, 2, 2)
    return builder.as_markup()


def avatar_style_keyboard(lang_code: str):
    """Avatar style picker inline keyboard"""
    from languages import get_string
    
    # Top styles
    styles = [
        ("realistic", "📸 Realistic"),
        ("anime", "🎌 Anime"),
        ("oil_painting", "🖼️ Oil"),
        ("watercolor", "💧 Watercolor"),
        ("sketch", "✏️ Sketch"),
        ("3d_render", "🎮 3D"),
        ("cyberpunk", "🤖 Cyberpunk"),
        ("fantasy", "🐉 Fantasy"),
        ("cartoon", "📺 Cartoon"),
        ("pixel", "📟 Pixel"),
    ]
    
    builder = InlineKeyboardBuilder()
    for sid, sname in styles:
        builder.button(text=sname, callback_data=f"style:{sid}")
    
    builder.adjust(2, 2, 2, 2, 2)
    builder.row(
        types.InlineKeyboardButton(text=get_string(lang_code, "back"), callback_data="main_menu")
    )
    return builder.as_markup()


def back_keyboard(lang_code: str):
    """Simple back button"""
    from languages import get_string
    builder = InlineKeyboardBuilder()
    builder.button(text=get_string(lang_code, "back"), callback_data="main_menu")
    return builder.as_markup()


def share_keyboard(lang_code: str, bot_username: str, user_id: int):
    """Share bot link keyboard"""
    from languages import get_string
    builder = InlineKeyboardBuilder()
    
    share_url = f"https://t.me/{bot_username}?start=ref_{user_id}"
    builder.button(text=get_string(lang_code, "share_btn"), url=f"https://t.me/share/url?url={share_url}&text={get_string(lang_code, 'share_title')}")
    builder.button(text=get_string(lang_code, "home"), callback_data="main_menu")
    
    return builder.as_markup()


def shop_keyboard(lang_code: str):
    """Shop keyboard for buying diamonds"""
    from languages import get_string
    from config import ADMIN_USERNAME
    
    builder = InlineKeyboardBuilder()
    builder.button(text=get_string(lang_code, "shop_buy_btn"), callback_data="shop_star")
    builder.button(text=get_string(lang_code, "shop_contact"), url=f"https://t.me/{ADMIN_USERNAME}")
    builder.button(text=get_string(lang_code, "back"), callback_data="main_menu")
    builder.adjust(1)
    return builder.as_markup()


def admin_contact_keyboard(lang_code: str):
    """Admin contact keyboard"""
    from config import ADMIN_USERNAME
    builder = InlineKeyboardBuilder()
    builder.button(text="📞 Contact @DMBS7_r", url=f"https://t.me/{ADMIN_USERNAME}")
    builder.button(text="🏠 Home", callback_data="main_menu")
    builder.adjust(1)
    return builder.as_markup()