import os
import logging
from dotenv import load_dotenv
from bot_modules import bot, auto_responses
from bot_modules.config import load_auto_responses
import bot_modules.events
import bot_modules.commands

# Set up logging to simplify errors
logging.basicConfig(level=logging.ERROR)
logger = logging.getLogger('discord')
logger.setLevel(logging.CRITICAL)

load_dotenv()
TOKEN = os.getenv('DISCORD_TOKEN')
auto_responses.update(load_auto_responses())

if __name__ == "__main__":
    if not TOKEN or TOKEN == "your_user_token_here":
        print("❌ No token!")
    else:
        try:
            bot.run(TOKEN)
        except KeyboardInterrupt:
            pass
        except Exception as e:
            if "curl: (6)" in str(e) or "Could not resolve host" in str(e):
                print(f"❌ Connection Error: Could not resolve Discord gateway. Please check your internet connection or DNS.")
            elif "LoginFailure" in str(e):
                 print("❌ Invalid token!")
            else:
                print(f"❌ An error occurred: {e}")
