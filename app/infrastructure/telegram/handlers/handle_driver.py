from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes
from app.application.services.driver_service import DriverService

def register_handlers(app: Application, driver_service: DriverService):
    app.add_handler(CommandHandler("driver", lambda update, context: handle_driver(update, context, driver_service)))

async def handle_driver(update: Update, context: ContextTypes.DEFAULT_TYPE, driver_service: DriverService):
    args = context.args

    name = args[0]
    try:
        driver = await driver_service.get_driver(name)
        laps = driver.laps
        await update.message.reply_text(f"{driver.driver_name} tiene {len(laps)} vueltas registradas.")
    except ValueError:
        await update.message.reply_text(f"Piloto '{name}' no encontrado.")