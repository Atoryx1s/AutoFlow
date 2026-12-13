import asyncio
import calendar
import datetime
import logging
from telegram.ext import CallbackContext
from src.config import CHAT_ID, TIMEZONE
from src.database import is_today_check_completed
from src.i18n import t
from src.services.reports import generate_monthly_report
from src.services.weather import get_weather

logger = logging.getLogger(__name__)

def is_weekday():
    return datetime.datetime.now(TIMEZONE).weekday() < 5

def get_job_lang(context: CallbackContext) -> str:
    if context and getattr(context, "application", None):
        return context.application.bot_data.get("lang", "sk")
    return "sk"

async def send_question(chat_id, context, question_idx):
    from src.bot.handlers import send_question_impl
    await send_question_impl(chat_id, context, question_idx)

async def send_daily_check(context: CallbackContext):
    try:
        # if not is_weekday():
        #     logger.info("Dnes je voľný deň – oznámenie sa nezasiela")
        #     return

        lang = get_job_lang(context)
        date = datetime.datetime.now(TIMEZONE).strftime("%d.%m.%Y")

        await context.bot.send_message(chat_id=CHAT_ID, text=t("daily_greeting", lang))
        await context.bot.send_message(chat_id=CHAT_ID, text=t("daily_activated", lang))
        await context.bot.send_message(chat_id=CHAT_ID, text=t("daily_today", lang, date=date))
        await context.bot.send_message(chat_id=CHAT_ID, text=f"{t('weather_label', lang)}: {get_weather()}")
        await context.bot.send_message(chat_id=CHAT_ID, text=t("daily_lets_go", lang))

        await send_question(CHAT_ID, context, 0)
    except Exception as e:
        logger.error(f"Chyba v send_daily_check: {e}")

async def send_check_reminder(context: CallbackContext):
    try:
        if not is_weekday():
            return
        if not await asyncio.to_thread(is_today_check_completed):
            lang = get_job_lang(context)
            deadline = context.job.data.get("deadline", "12:00") if context.job and context.job.data else "12:00"
            await context.bot.send_message(
                chat_id=CHAT_ID,
                text=t("reminder", lang, deadline=deadline)
            )
    except Exception as e:
        logger.error(f"Chyba v send_check_reminder: {e}")

async def monthly_auto_report(context: CallbackContext):
    try:
        today = datetime.datetime.now(TIMEZONE)
        last_day = calendar.monthrange(today.year, today.month)[1]
        if today.day == last_day:
            await generate_monthly_report(None, context, month_offset=0)
    except Exception as e:
        logger.error(f"Chyba v monthly_auto_report: {e}")