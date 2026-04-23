"""Application entry: polling, handlers, logging."""

from __future__ import annotations

import asyncio
import logging

from telegram.ext import Application, CallbackQueryHandler, CommandHandler

from bot.config import load_settings
from bot.handlers import cmd_menu, cmd_start, on_callback

logging.basicConfig(
    format="%(asctime)s %(levelname)s %(name)s %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)


def _ensure_event_loop() -> None:
    """PTB calls asyncio.get_event_loop(); Python 3.12+ has none on the main thread until set."""
    try:
        asyncio.get_event_loop()
    except RuntimeError:
        asyncio.set_event_loop(asyncio.new_event_loop())


def build_application() -> Application:
    settings = load_settings()
    app = (
        Application.builder()
        .token(settings.bot_token)
        .build()
    )
    app.bot_data["settings"] = settings

    app.add_handler(CommandHandler("start", cmd_start))
    app.add_handler(CommandHandler("menu", cmd_menu))
    app.add_handler(CallbackQueryHandler(on_callback))

    return app


def main() -> None:
    _ensure_event_loop()
    app = build_application()
    logger.info("Starting bot (long polling)")
    app.run_polling()


if __name__ == "__main__":
    main()
