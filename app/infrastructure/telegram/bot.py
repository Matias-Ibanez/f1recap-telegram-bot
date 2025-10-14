import os
from dotenv import load_dotenv
from telegram.ext import Application
from app.infrastructure.telegram.commands import register_commands
from app.infrastructure.telegram.handlers.handle_driver import register_handlers

def init_bot(driver_service):
    load_dotenv()
    token = os.getenv("TELEGRAM_TOKEN")

    app = Application.builder().token(token).build()

    register_commands(app, driver_service)
    register_handlers(app, driver_service)

    app.run_polling()

