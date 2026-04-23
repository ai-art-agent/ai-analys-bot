"""Inline keyboards and callback_data constants."""

from __future__ import annotations

from telegram import InlineKeyboardButton, InlineKeyboardMarkup

from bot.config import Settings

# --- callback_data ---
CB_DISCLAIMER_AGREE = "d_agree"
CB_WELCOME_ABOUT = "w_about"
CB_WELCOME_HOW = "w_how"
CB_WELCOME_INCOME = "w_inc"
CB_WELCOME_RESULTS = "w_res"
CB_WELCOME_BUY = "w_buy"
CB_MENU = "menu"
CB_ABOUT = "about"
CB_HOW = "how"
CB_ADV = "adv"
CB_INCOME = "inc"
CB_RESULTS = "res"
CB_FAQ = "faq"
CB_BUY = "buy"
CB_EXAMPLE = "ex"
CB_BUY_FAQ = "buy_faq"


def kb_disclaimer() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        [
            [
                InlineKeyboardButton(
                    "✅ Я согласен с дисклеймером и хочу продолжить",
                    callback_data=CB_DISCLAIMER_AGREE,
                )
            ],
        ]
    )


def kb_welcome(settings: Settings) -> InlineKeyboardMarkup:
    p = settings.product_name
    return InlineKeyboardMarkup(
        [
            [InlineKeyboardButton(f"🔍 Что такое {p}", callback_data=CB_WELCOME_ABOUT)],
            [InlineKeyboardButton("▶️ Как это работает", callback_data=CB_WELCOME_HOW)],
            [InlineKeyboardButton("💰 Потенциал дохода", callback_data=CB_WELCOME_INCOME)],
            [InlineKeyboardButton("📊 Реальные результаты", callback_data=CB_WELCOME_RESULTS)],
            [InlineKeyboardButton(f"🛒 Купить {p}", callback_data=CB_WELCOME_BUY)],
        ]
    )


def kb_main_menu() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        [
            [InlineKeyboardButton("🔍 О продукте", callback_data=CB_ABOUT)],
            [InlineKeyboardButton("▶️ Как работает", callback_data=CB_HOW)],
            [InlineKeyboardButton("⭐ Преимущества", callback_data=CB_ADV)],
            [InlineKeyboardButton("💰 Потенциал дохода", callback_data=CB_INCOME)],
            [InlineKeyboardButton("📊 Реальные результаты", callback_data=CB_RESULTS)],
            [InlineKeyboardButton("❓ FAQ", callback_data=CB_FAQ)],
            [InlineKeyboardButton("🛒 Купить сейчас", callback_data=CB_BUY)],
        ]
    )


def kb_about() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        [
            [InlineKeyboardButton("▶️ Как запустить", callback_data=CB_HOW)],
            [InlineKeyboardButton("💰 Потенциал дохода", callback_data=CB_INCOME)],
            [InlineKeyboardButton("🛒 Купить", callback_data=CB_BUY)],
        ]
    )


def kb_how() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        [
            [InlineKeyboardButton("📲 Показать пример анализа", callback_data=CB_EXAMPLE)],
            [InlineKeyboardButton("💰 Потенциал дохода", callback_data=CB_INCOME)],
            [InlineKeyboardButton("🛒 Купить пакет", callback_data=CB_BUY)],
        ]
    )


def kb_advantages(settings: Settings) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        [
            [InlineKeyboardButton("💰 Потенциал дохода", callback_data=CB_INCOME)],
            [InlineKeyboardButton("📊 Реальные результаты", callback_data=CB_RESULTS)],
            [InlineKeyboardButton(f"🛒 Купить {settings.product_name}", callback_data=CB_BUY)],
        ]
    )


def kb_income() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        [
            [InlineKeyboardButton("📊 Реальные результаты", callback_data=CB_RESULTS)],
            [InlineKeyboardButton("🛒 Купить и начать использовать", callback_data=CB_BUY)],
        ]
    )


def kb_results(settings: Settings) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        [
            [InlineKeyboardButton("💰 Потенциал дохода", callback_data=CB_INCOME)],
            [InlineKeyboardButton(f"🛒 Купить {settings.product_name}", callback_data=CB_BUY)],
        ]
    )


def kb_buy(settings: Settings) -> InlineKeyboardMarkup:
    pay_label = f"💳 Купить за {settings.price_sale} {settings.currency}"
    return InlineKeyboardMarkup(
        [
            [InlineKeyboardButton(pay_label, url=settings.payment_url)],
            [InlineKeyboardButton("❓ Задать вопрос перед покупкой", callback_data=CB_BUY_FAQ)],
            [InlineKeyboardButton("🔙 Вернуться в меню", callback_data=CB_MENU)],
        ]
    )


def kb_faq() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup([[InlineKeyboardButton("🔙 Вернуться в меню", callback_data=CB_MENU)]])


def kb_example() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        [
            [InlineKeyboardButton("💰 Потенциал дохода", callback_data=CB_INCOME)],
            [InlineKeyboardButton("🛒 Купить пакет", callback_data=CB_BUY)],
        ]
    )
