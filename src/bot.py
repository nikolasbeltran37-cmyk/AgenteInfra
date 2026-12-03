"""Bot de Telegram con long polling (python-telegram-bot)."""
import asyncio
import logging
from telegram import Update
from telegram.constants import ChatAction
from telegram.ext import Application, CommandHandler, MessageHandler, ContextTypes, filters
from . import config
from .agent.agent import procesar

logging.basicConfig(level=logging.INFO)
logging.getLogger("httpx").setLevel(logging.WARNING)


async def start(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Hola, soy un asistente de Infraestructura de TI. Pregúntame conceptos del corpus "
        "o pídeme cálculos de disponibilidad/SLA.")


async def mensaje(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    await update.effective_chat.send_action(ChatAction.TYPING)
    try:
        r = await asyncio.to_thread(procesar, update.message.text)
        texto = r["respuesta"]
    except Exception:
        logging.exception("fallo procesando mensaje")
        texto = "Ocurrió un error procesando tu pregunta. Intenta de nuevo."
    await update.message.reply_text(texto[:4000])


def main():
    app = Application.builder().token(config.TELEGRAM_BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, mensaje))
    app.run_polling()


if __name__ == "__main__":
    main()
