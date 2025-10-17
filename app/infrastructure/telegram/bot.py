import os
from dotenv import load_dotenv
from telegram.ext import Application

from app.application.services.driver_service import DriverService
from app.application.services.laps_service import LapsService
from app.application.services.session_result_service import SessionResultService
from app.application.services.team_radio_service import TeamRadioService


from app.infrastructure.telegram.commands import register_commands
from app.infrastructure.telegram.handlers.register_handlers import register_handlers

def init_bot(
driver_service: DriverService,
    laps_service: LapsService,
    session_result_service: SessionResultService,
    team_radio_service: TeamRadioService
):
    load_dotenv()
    token = os.getenv("TELEGRAM_TOKEN")

    app = Application.builder().token(token).build()

    register_commands(app, driver_service, session_result_service, team_radio_service)
    register_handlers(app, driver_service, session_result_service, team_radio_service)

    app.run_polling()

