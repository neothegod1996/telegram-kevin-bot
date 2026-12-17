import os
from dotenv import load_dotenv
from pyrogram.enums import MessageMediaType

from bot.enums import CaptionVariables

if os.path.exists("config.env"):
    load_dotenv("config.env")
else:
    load_dotenv()


def is_enabled(value, default):
    if value.lower() in ["true", "yes", "1", "enable", "y"]:
        return True
    elif value.lower() in ["false", "no", "0", "disable", "n"]:
        return False
    else:
        return default


class Config(object):
    API_ID = int(os.environ.get("API_ID"))
    API_HASH = os.environ.get("API_HASH")
    BOT_TOKEN = os.environ.get("BOT_TOKEN")
    DATABASE_NAME = os.environ.get("DATABASE_NAME", "tg_bot")
    DATABASE_URL = os.environ.get("DATABASE_URL", None)
    OWNER_ID = os.environ.get("OWNER_ID")

    # LOG CHANNELS
    USER_INFO_LOG = int(os.environ.get("USER_INFO_LOG", 0))
    FILES_LOG = int(os.environ.get("FILES_LOG", 0))

    # Notion
    NOTION_TOKEN = os.environ.get("NOTION_TOKEN")
    NOTION_PARENT_PAGE_ID = os.environ.get("NOTION_PARENT_PAGE_ID")

    # Optional
    WEB_SERVER = is_enabled(os.environ.get("WEB_SERVER", "False"), False)
    SLEEP_TIME = int(os.environ.get("SLEEP_TIME", 60))
    # Pause after each batch item that actually hits Telegram (not empty ID gaps / ledger skips).
    BATCH_SLEEP_TIME = int(os.environ.get("BATCH_SLEEP_TIME", 3))
    # Recoverable per-message failures are retried automatically before pausing.
    BATCH_AUTO_RETRY_ATTEMPTS = int(os.environ.get("BATCH_AUTO_RETRY_ATTEMPTS", 3))
    BATCH_AUTO_RETRY_DELAY = int(os.environ.get("BATCH_AUTO_RETRY_DELAY", 120))
    BATCH_AUTO_RESUME_ON_START = is_enabled(
        os.environ.get("BATCH_AUTO_RESUME_ON_START", "false"), False
    )

    # Operator
    CLIENTS = {}
    TRANSFERS = {}

    ALL_MEDIA_TYPES = {
        MessageMediaType.PHOTO.value: "📷 Photo",
        MessageMediaType.VIDEO.value: "🎥 Video", 
        MessageMediaType.AUDIO.value: "🎵 Audio",
        MessageMediaType.DOCUMENT.value: "📄 Document",
        "text": "📄 Text",
    }

    if OWNER_ID.isdigit():
        OWNER_ID = int(OWNER_ID)

class Script(object):

    START_MESSAGE = """💾 **Welcome to the Ultimate Content Saver Bot on Telegram!** 💾

**Steps to Get Started:**
1. **Log in** to your account by sending /account along with your Phone number. 🔑  
2. **Send me any message link**, and I’ll safely store it for you! 🗂️  
3. **Explore my advanced features** by tapping the **Settings** button below. ⚙️"""

    RESTART_MESSAGE = "🔄 ** Bot is restarting, please re download your in progress files after few seconds **"

    HELP_MESSAGE_1 = """**💡 Help Section:**

1. **🔐 How to Login:**  
   To login, simply type /account and click on login button, then enter your phone number and verification code.

2. **📥 How to Upload:**  
   After logging in, just copy and paste the message link from any channel or group to upload content.

3. **❓ Need More Help?**  
   Feel free to contact our support team for any queries or assistance.
"""

    DEFAULT_CAPTION = "{%s}" % CaptionVariables.CAPTION.value
    PROGRESS_MESSAGE = """**╔══❰ {mode} ❱══❍
║╭━➣
║┣⪼ 📊 **Progress:** {percentage}%
║┣
║┣⪼ {progress}
║┣
║┣⪼ **Done:** {finished} of {total}
║┣
║┣⪼ ⚡ **Speed:** {speed}/s
║┣
║┣⪼ ⏰ **ETA:** {eta}
║╰━➣
╚════════════════❍**"""
