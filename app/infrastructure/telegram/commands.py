from telegram.ext import Application, CommandHandler
from app.infrastructure.telegram.handlers.handle_resumen import handle_resumen
from app.application.services.driver_service import DriverService
from app.application.services.session_result_service import SessionResultService
from app.application.services.team_radio_service import TeamRadioService

def register_commands(
    app: Application,
    driver_service: DriverService,
    session_result_service: SessionResultService,
    team_radio_service: TeamRadioService
):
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