import asyncio
import logging
import os
import sys
from datetime import datetime

from aiohttp import web
from aiogram import Bot, Dispatcher, types
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.fsm.storage.memory import MemoryStorage

from config import BOT_TOKEN, CHANNEL_USERNAME
from handlers import router
from admin_handlers import admin_router
from database import db

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(sys.stdout),
        logging.FileHandler('bot.log')
    ]
)
logger = logging.getLogger(__name__)

# Initialize bot and dispatcher
bot = Bot(
    token=BOT_TOKEN,
    default=DefaultBotProperties(parse_mode=ParseMode.HTML)
)
storage = MemoryStorage()
dp = Dispatcher(storage=storage)

# Include routers
dp.include_router(router)
dp.include_router(admin_router)


async def on_startup():
    """Startup actions"""
    bot_info = await bot.get_me()
    logger.info(f"Bot started: @{bot_info.username}")
    logger.info(f"Bot ID: {bot_info.id}")
    logger.info(f"Database initialized: bot_database.db")
    
    # Set bot commands
    commands = [
        types.BotCommand(command="start", description="🚀 Start the bot"),
        types.BotCommand(command="menu", description="🏠 Main Menu"),
        types.BotCommand(command="language", description="🌍 Change Language"),
    ]
    await bot.set_my_commands(commands)
    
    # Verify channel exists
    try:
        chat = await bot.get_chat(f"@{CHANNEL_USERNAME}")
        logger.info(f"Channel @{CHANNEL_USERNAME} found: {chat.title}")
    except Exception as e:
        logger.warning(f"Channel @{CHANNEL_USERNAME} not accessible: {e}")
        logger.warning("Make sure the bot is an admin in the channel!")


async def on_shutdown():
    """Shutdown actions"""
    logger.info("Bot shutting down...")


async def start_health_server():
    """
    JustRunMy.App (and most container hosts) only mark a deploy as finished
    once the app is listening on an HTTP port. This bot itself only does
    Telegram long-polling and never opens a port, so without this the
    platform waits forever and the deploy never leaves 'in progress'.
    """
    async def health(request):
        return web.Response(text="OK")

    app = web.Application()
    app.router.add_get("/", health)
    app.router.add_get("/health", health)

    runner = web.AppRunner(app)
    await runner.setup()

    port = int(os.getenv("PORT", "8080"))
    site = web.TCPSite(runner, "0.0.0.0", port)
    await site.start()
    logger.info(f"Health check server listening on 0.0.0.0:{port}")


async def main():
    """Main entry point"""
    logger.info("Starting AI Avatar Studio Bot...")
    
    # Start the tiny health-check web server so the hosting platform
    # sees an open port and marks the deploy as live.
    await start_health_server()
    
    # Start polling (on_startup/on_shutdown are called automatically by aiogram)
    try:
        await dp.start_polling(
            bot,
            allowed_updates=dp.resolve_used_update_types(),
            on_startup=on_startup,
            on_shutdown=on_shutdown
        )
    except Exception as e:
        logger.error(f"Fatal error: {e}")
    finally:
        await bot.session.close()


if __name__ == "__main__":
    asyncio.run(main())