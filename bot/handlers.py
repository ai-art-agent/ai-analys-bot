"""Command and callback handlers."""

from __future__ import annotations

import html
import logging

from telegram import Update
from telegram.constants import ParseMode
from telegram.ext import ContextTypes

from bot.config import Settings
from bot import keyboards as kb
from bot import texts as t

logger = logging.getLogger(__name__)


def _settings(context: ContextTypes.DEFAULT_TYPE) -> Settings:
    s = context.bot_data.get("settings")
    if not isinstance(s, Settings):
        raise RuntimeError("settings missing in bot_data")
    return s


def _pf(template: str, settings: Settings) -> str:
    return template.format(product=settings.product_name)


def _fmt(title: str, body: str) -> str:
    return f"<b>{html.escape(title)}</b>\n\n{html.escape(body)}"


def _buy_html(settings: Settings) -> str:
    name = html.escape(settings.product_name)
    o = html.escape(settings.price_original)
    sale = html.escape(settings.price_sale)
    c = html.escape(settings.currency)
    title = f"🛒 Купить {name}"
    block = f"""Специальная цена сегодня:
<s>{o} {c}</s>
<b>{sale} {c}</b>

Вы получаете:

Готовые системные промпты для ChatGPT и Grok
Подробную инструкцию по использованию
Доступ к обновлениям системы

Один раз оплатив пакет, вы получаете инструмент, которым можно пользоваться постоянно."""
    return f"<b>{title}</b>\n\n{block}"


async def cmd_start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not update.message:
        return
    settings = _settings(context)
    await update.message.reply_text(_pf(t.DISCLAIMER, settings), reply_markup=kb.kb_disclaimer())


async def cmd_menu(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not update.message:
        return
    await update.message.reply_text(
        t.MAIN_MENU_TEXT,
        reply_markup=kb.kb_main_menu(),
    )


async def on_callback(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    q = update.callback_query
    if not q or not q.data or not q.message:
        return
    data = q.data
    settings = _settings(context)

    try:
        await q.answer()
    except Exception:
        logger.exception("callback answer failed")

    if data == kb.CB_DISCLAIMER_AGREE:
        await q.message.reply_text(
            _fmt(_pf(t.WELCOME_TITLE, settings), _pf(t.WELCOME_BODY, settings)),
            parse_mode=ParseMode.HTML,
            reply_markup=kb.kb_welcome(settings),
        )
        return

    if data == kb.CB_MENU:
        await q.message.reply_text(t.MAIN_MENU_TEXT, reply_markup=kb.kb_main_menu())
        return

    if data in (kb.CB_WELCOME_ABOUT, kb.CB_ABOUT):
        await q.message.reply_text(
            _fmt(_pf(t.ABOUT_TITLE, settings), _pf(t.ABOUT_BODY, settings)),
            parse_mode=ParseMode.HTML,
            reply_markup=kb.kb_about(),
        )
        return

    if data in (kb.CB_WELCOME_HOW, kb.CB_HOW):
        await q.message.reply_text(
            _fmt(_pf(t.HOW_TITLE, settings), _pf(t.HOW_BODY, settings)),
            parse_mode=ParseMode.HTML,
            reply_markup=kb.kb_how(),
        )
        return

    if data == kb.CB_ADV:
        await q.message.reply_text(
            _fmt(_pf(t.ADV_TITLE, settings), _pf(t.ADV_BODY, settings)),
            parse_mode=ParseMode.HTML,
            reply_markup=kb.kb_advantages(settings),
        )
        return

    if data in (kb.CB_WELCOME_INCOME, kb.CB_INCOME):
        await q.message.reply_text(
            _fmt(_pf(t.INCOME_TITLE, settings), _pf(t.INCOME_BODY, settings)),
            parse_mode=ParseMode.HTML,
            reply_markup=kb.kb_income(),
        )
        return

    if data in (kb.CB_WELCOME_RESULTS, kb.CB_RESULTS):
        await q.message.reply_text(
            _fmt(_pf(t.RESULTS_TITLE, settings), _pf(t.RESULTS_BODY, settings)),
            parse_mode=ParseMode.HTML,
            reply_markup=kb.kb_results(settings),
        )
        return

    if data in (kb.CB_FAQ, kb.CB_BUY_FAQ):
        await q.message.reply_text(
            _fmt(t.FAQ_TITLE, t.FAQ_BODY),
            parse_mode=ParseMode.HTML,
            reply_markup=kb.kb_faq(),
        )
        return

    if data in (kb.CB_WELCOME_BUY, kb.CB_BUY):
        await q.message.reply_text(
            _buy_html(settings),
            parse_mode=ParseMode.HTML,
            reply_markup=kb.kb_buy(settings),
        )
        return

    if data == kb.CB_EXAMPLE:
        await q.message.reply_text(
            _fmt(t.EXAMPLE_TITLE, t.EXAMPLE_BODY),
            parse_mode=ParseMode.HTML,
            reply_markup=kb.kb_example(),
        )
        return
