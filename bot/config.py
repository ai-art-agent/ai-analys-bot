"""Load and validate environment configuration."""

from __future__ import annotations

import os
from dataclasses import dataclass

from dotenv import load_dotenv

load_dotenv()


def _validate_bot_token_format(token: str) -> None:
    """Telegram API expects `<bot_id>:<secret>` from @BotFather; other strings return 404."""
    parts = token.split(":")
    if len(parts) != 2 or not parts[0].isdigit() or not parts[1].strip():
        raise RuntimeError(
            "BOT_TOKEN must be the full token from @BotFather in the form "
            "'<digits>:<secret>' (for example 7123456789:AAH...). "
            "A hex string without ':' is not a Telegram bot token. "
            "In Telegram open @BotFather → /mybots → your bot → API Token."
        )


@dataclass(frozen=True)
class Settings:
    bot_token: str
    product_name: str
    price_original: str
    price_sale: str
    currency: str
    payment_url: str


def load_settings() -> Settings:
    token = os.environ.get("BOT_TOKEN", "").strip()
    if not token:
        raise RuntimeError(
            "BOT_TOKEN is required. Set it in .env (see .env.example). "
            "Get the token from @BotFather on Telegram."
        )
    _validate_bot_token_format(token)

    product_name = os.environ.get("PRODUCT_NAME", "SportPro AI").strip() or "SportPro AI"
    price_original = os.environ.get("PRICE_ORIGINAL", "5999").strip() or "5999"
    price_sale = os.environ.get("PRICE_SALE", "999").strip() or "999"
    currency = os.environ.get("CURRENCY", "₽").strip() or "₽"
    payment_url = os.environ.get("PAYMENT_URL", "").strip()
    if not payment_url:
        raise RuntimeError("PAYMENT_URL is required")

    return Settings(
        bot_token=token,
        product_name=product_name,
        price_original=price_original,
        price_sale=price_sale,
        currency=currency,
        payment_url=payment_url,
    )
