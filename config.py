import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN", "8653478006:AAH0CuxrfwRx667IUQw5PigO8SZjdJSq_No")
CHANNEL_USERNAME = "BS7_Tech"
ADMIN_USERNAME = "DMBS7_r"
ADMIN_ID = 123456789  # Your admin Telegram ID - change this

# Diamond pricing
DIAMONDS_PER_SHARE = 3  # Diamonds for sharing bot link
DIAMONDS_PER_REDEEM = 12  # Diamonds per redeem code
DIAMONDS_PER_AVATAR = 3  # Diamonds needed for 1 extra avatar
DAILY_LIMIT = 5  # Max avatars per day

# Premium pricing
REDEEM_PRICE_TEXT = "💎 12 الماس - 5$"