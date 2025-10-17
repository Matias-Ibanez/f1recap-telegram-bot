import aiohttp
import tempfile
from telegram import Update
from telegram.ext import ContextTypes
from app.application.services.driver_service import DriverService
from app.application.services.team_radio_service import TeamRadioService
from app.application.services.session_result_service import SessionResultService
import logging
import os



logger = logging.getLogger(__name__)


async def handle_resumen(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
    session_result_service: SessionResultService,
    driver_service: DriverService,
    team_radio_service: TeamRadioService
) -> None:
    try:
        winner = session_result_service.get_winner(driver_service)
        if winner is None:
            await update.message.reply_text("No se encontró al ganador.")
            return

        driver_number = winner.driver_number
        full_name = winner.full_name
        headshot_url = winner.headshot_url
        radio_url = team_radio_service.get_radio(winner)

        resumen = f"""🏁 ¡Final de carrera!

    El gran campeón de la jornada fue {full_name}, quien dominó la pista con autoridad y se llevó todos los aplausos.

    🎧 Escuchemos ahora el emocionante audio del ganador, ¡una celebración que quedará en la memoria de los fanáticos!"""

        await update.message.reply_text(resumen)

        async with aiohttp.ClientSession() as session:
            async with session.get(headshot_url) as img_response:
                if img_response.status == 200:
                    with tempfile.NamedTemporaryFile(delete=False, suffix=".jpg") as img_file:
                        img_file.write(await img_response.read())
                        temp_img_path = img_file.name

                    await update.message.reply_photo(photo=temp_img_path)
                    os.remove(temp_img_path)
                else:
                    await update.message.reply_text("No se pudo cargar la imagen del ganador.")

            async with session.get(radio_url) as audio_response:
                if audio_response.status == 200:
                    with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as audio_file:
                        audio_file.write(await audio_response.read())
                        temp_audio_path = audio_file.name

                    await update.message.reply_audio(audio=temp_audio_path)
                    os.remove(temp_audio_path)
                else:
                    await update.message.reply_text("No se pudo descargar el audio del ganador.")

    except Exception as e:
        logger.exception("Error al generar el resumen")
        await update.message.reply_text("No se pudo generar el resumen.")


