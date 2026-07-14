import asyncio
import random
import string
from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup

from config import ADMIN_ID
from database import db
from languages import get_string

admin_router = Router()


class AdminStates(StatesGroup):
    waiting_add_code = State()


# Admin check
def is_admin(user_id: int) -> bool:
    return user_id == ADMIN_ID


@admin_router.message(Command("admin"))
async def admin_panel(message: Message):
    user_id = message.from_user.id
    if not is_admin(user_id):
        await message.answer("❌ Access denied.")
        return
    
    stats = db.get_stats()
    codes = db.get_all_codes()
    used_codes = sum(1 for c in codes if c["used"])
    total_codes = len(codes)
    
    text = f"""
👑 <b>Admin Panel</b>

━━━━━━━━━━━━━━━
📊 <b>Statistics:</b>
👥 Total Users: {stats['total_users']}
💎 Total Diamonds Earned: {stats['total_diamonds']}
🎨 Total Avatars Created: {stats['total_avatars']}
📈 Active Today: {stats['active_today']}

🎫 Redeem Codes: {used_codes}/{total_codes} used
━━━━━━━━━━━━━━━

<b>Commands:</b>
/add_codes N - Add N random codes
/add_code CODE - Add specific code
/stats - Show this panel
/codes - Show all codes
    """.strip()
    
    await message.answer(text, parse_mode="HTML")


@admin_router.message(Command("add_codes"))
async def add_bulk_codes(message: Message):
    user_id = message.from_user.id
    if not is_admin(user_id):
        return
    
    args = message.text.split()
    if len(args) < 2:
        await message.answer("Usage: /add_codes 30")
        return
    
    try:
        count = int(args[1])
    except:
        await message.answer("Invalid count.")
        return
    
    codes = []
    for _ in range(count):
        code = ''.join(random.choices(string.ascii_uppercase + string.digits, k=12))
        codes.append(code)
    
    db.add_bulk_redeem_codes(codes)
    
    text = f"✅ Added {count} redeem codes:\n\n"
    for code in codes[:10]:
        text += f"• <code>{code}</code> - 12 💎\n"
    if count > 10:
        text += f"... and {count - 10} more\n"
    
    await message.answer(text, parse_mode="HTML")


@admin_router.message(Command("add_code"))
async def add_single_code(message: Message):
    user_id = message.from_user.id
    if not is_admin(user_id):
        return
    
    args = message.text.split()
    if len(args) < 2:
        await message.answer("Usage: /add_code YOURCODE")
        return
    
    code = args[1].upper()
    diamonds = 12
    if len(args) >= 3:
        try:
            diamonds = int(args[2])
        except:
            pass
    
    db.add_redeem_code(code, diamonds)
    await message.answer(f"✅ Code <code>{code}</code> added with {diamonds} 💎!", parse_mode="HTML")


@admin_router.message(Command("codes"))
async def list_codes(message: Message):
    user_id = message.from_user.id
    if not is_admin(user_id):
        return
    
    codes = db.get_all_codes()
    
    if not codes:
        await message.answer("No codes exist.")
        return
    
    text = "🎫 <b>All Redeem Codes:</b>\n\n"
    for c in codes[:30]:
        status = "✅ Used" if c["used"] else "🆕 Available"
        used_by = f" by {c['used_by']}" if c["used_by"] else ""
        text += f"• <code>{c['code']}</code> — {c['diamonds']}💎 — {status}{used_by}\n"
    
    if len(codes) > 30:
        text += f"\n... and {len(codes) - 30} more"
    
    # Split if too long
    if len(text) > 4000:
        for i in range(0, len(text), 3500):
            await message.answer(text[i:i+3500], parse_mode="HTML")
    else:
        await message.answer(text, parse_mode="HTML")


@admin_router.message(Command("stats"))
async def show_stats(message: Message):
    await admin_panel(message)


@admin_router.message(Command("broadcast"))
async def broadcast(message: Message):
    user_id = message.from_user.id
    if not is_admin(user_id):
        return
    
    args = message.text.split(maxsplit=1)
    if len(args) < 2:
        await message.answer("Usage: /broadcast Your message here")
        return
    
    msg = args[1]
    users = db.get_all_users()
    sent = 0
    
    await message.answer(f"📤 Broadcasting to {len(users)} users...")
    
    from main import bot
    for user in users:
        try:
            await bot.send_message(user["user_id"], msg, parse_mode="HTML")
            sent += 1
            await asyncio.sleep(0.05)  # Rate limit
        except:
            pass
    
    await message.answer(f"✅ Broadcast sent to {sent}/{len(users)} users.")