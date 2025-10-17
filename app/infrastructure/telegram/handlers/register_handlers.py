from telegram.ext import Application, CommandHandler
from telegram import Update
from telegram.ext import ContextTypes

from app.application.services.driver_service import DriverService
from app.application.services.session_result_service import SessionResultService
from app.application.services.team_radio_service import TeamRadioService

from app.infrastructure.telegram.handlers.handle_driver import handle_driver
from app.infrastructure.telegram.handlers.handle_resumen import handle_resumen

def register_handlers(
    app: Application,
    driver_service: DriverService,
    session_result_service: SessionResultService,
    team_radio_service: TeamRadioService,
):
    app.add_handler(CommandHandler(
        "driver",
        lambda update, context: handle_driver(update, context, driver_service)
    ))

    app.add_handler(CommandHandler(
        "resumen",
        lambda update, context: handle_resumen(
            update,
            context,
            session_result_service,
            driver_service,
            team_radio_service
        )
    ))