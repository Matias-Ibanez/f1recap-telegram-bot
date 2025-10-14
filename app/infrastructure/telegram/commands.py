from telegram.ext import Application, CommandHandler
from app.infrastructure.telegram.handlers.handle_driver import handle_driver
from app.application.services.driver_service import DriverService

def register_commands(app: Application, driver_service: DriverService):
    app.add_handler(CommandHandler("driver", lambda update, context: handle_driver(update, context, driver_service)))