import html
import logging
import os
from typing import Optional

from aiogram import Bot, Dispatcher, Router
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.filters import Command, CommandStart
from aiogram.types import (
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    MenuButtonWebApp,
    Message,
    WebAppInfo,
)
from dotenv import load_dotenv

from backend.database import get_user_invitations, upsert_user

load_dotenv()

logger = logging.getLogger(__name__)

BOT_TOKEN = os.getenv("BOT_TOKEN") or ""
_vercel_url = os.getenv("VERCEL_URL")
_default_base = f"https://{_vercel_url}" if _vercel_url else "http://localhost:8000"
BASE_URL = (os.getenv("BASE_URL") or _default_base).rstrip("/")

router = Router()


def get_webapp_url() -> str:
    return f"{BASE_URL}/webapp/"


def build_start_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="✨ Taklifnoma yaratish",
                    web_app=WebAppInfo(url=get_webapp_url()),
                )
            ]
        ]
    )


@router.message(CommandStart())
async def cmd_start(message: Message, bot: Bot) -> None:
    """Foydalanuvchi /start bosganda salomlashadi, ID ni saqlaydi va Mini App tugmasini chiqaradi."""
    user = message.from_user
    if user:
        try:
            await upsert_user(
                telegram_id=user.id,
                username=user.username,
                full_name=user.full_name,
            )
        except Exception as exc:
            logger.error("Foydalanuvchini saqlashda xatolik: %s", exc)

        # Pastki Menu tugmasini ham Mini App ga sozlash
        try:
            await bot.set_chat_menu_button(
                chat_id=message.chat.id,
                menu_button=MenuButtonWebApp(
                    text="✨ Taklifnoma",
                    web_app=WebAppInfo(url=get_webapp_url()),
                ),
            )
        except Exception as exc:
            logger.debug("Menu button o'rnatishda ogohlantirish: %s", exc)

    first_name = html.escape(user.first_name) if user and user.first_name else "Mehmon"
    welcome_text = (
        f"Assalomu alaykum, <b>{first_name}</b>! 💖\n\n"
        "Men sun'iy intellekt (AI) yordamida bir necha soniyada "
        "<b>premium onlayn taklifnomalar</b> yaratib beruvchi botman.\n\n"
        "✨ <b>Nimalar yarata olasiz?</b>\n"
        "• 💍 Nikoh to'yi, 👑 Sunnat to'yi, 🎂 Tug'ilgan kun, 🥂 Yubiley\n"
        "• 💌 <b>Uchrashuvga taklif</b> — romantik konvert, yurakchalar va o'zgacha «Ha / Yo'q» o'yini\n\n"
        "🎨 <b>Imkoniyatlar:</b>\n"
        "• 9 ta yorqin va hashamatli vizual shablon\n"
        "• O'zbek, Rus va Ingliz tillarida\n"
        "• Muqova surati yuklash va Tadbir dasturi (Timeline)\n"
        "• Jonli teskari sanoq, mini-kalendar, xarita va fon musiqasi\n"
        "• Mehmonlar javobi (RSVP) darhol sizning Telegramingizga keladi!\n\n"
        "Boshlash uchun quyidagi tugmani bosing 👇"
    )

    await message.answer(
        welcome_text,
        reply_markup=build_start_keyboard(),
    )


@router.message(Command("my"))
async def cmd_my_invitations(message: Message) -> None:
    """Foydalanuvchining yaratgan taklifnomalari ro'yxatini ko'rsatadi."""
    user = message.from_user
    if not user:
        return

    try:
        invites = await get_user_invitations(user.id)
    except Exception as exc:
        logger.error("Taklifnomalarni olishda xatolik: %s", exc)
        await message.answer("⚠️ Taklifnomalarni yuklashda xatolik yuz berdi.")
        return

    if not invites:
        await message.answer(
            "Sizda hali yaratilgan taklifnomalar yo'q.\n"
            "Yangi taklifnoma yaratish uchun tugmani bosing:",
            reply_markup=build_start_keyboard(),
        )
        return

    lines = ["📩 <b>Sizning taklifnomalaringiz:</b>\n"]
    for idx, inv in enumerate(invites[:10], start=1):
        title = html.escape(inv["title_names"])
        event_type = html.escape(inv["event_type"])
        url = f"{BASE_URL}/invite/{inv['id']}"
        lines.append(f"{idx}. <b>{title}</b> ({event_type})\n🔗 {url}\n")

    await message.answer("\n".join(lines), disable_web_page_preview=True)


async def notify_owner_rsvp(
    bot: Optional[Bot],
    owner_telegram_id: int,
    title_names: str,
    guest_name: str,
    status: str,
    guests_count: int = 1,
    guest_message: Optional[str] = None,
) -> None:
    """Taklifnoma egasiga mehmonning RSVP javobi haqida Telegram bildirishnoma yuboradi."""
    if bot is None:
        logger.warning("Bot ishga tushirilmagan, RSVP bildirishnomasi yuborilmadi.")
        return

    safe_guest = html.escape(guest_name)
    safe_title = html.escape(title_names)
    is_going = status.lower() in {"going", "boraman", "yes", "attending"}

    if is_going:
        header = f"✅ <b>Yangi javob:</b> {safe_guest} kelishini tasdiqladi!"
    else:
        header = f"❌ <b>Yangi javob:</b> {safe_guest} kela olmasligini bildirdi."

    parts = [
        header,
        f"🎉 Tadbir: <b>{safe_title}</b>",
    ]
    if is_going and guests_count > 1:
        parts.append(f"👥 Mehmonlar soni: <b>{guests_count} kishi</b>")
    if guest_message and guest_message.strip():
        parts.append(f"💬 Tilak/Izoh: <i>{html.escape(guest_message.strip())}</i>")

    try:
        await bot.send_message(
            chat_id=owner_telegram_id,
            text="\n".join(parts),
        )
    except Exception as exc:
        logger.error(
            "Foydalanuvchiga (%s) RSVP bildirishnoma yuborishda xatolik: %s",
            owner_telegram_id,
            exc,
        )


def create_bot_and_dispatcher() -> tuple[Optional[Bot], Dispatcher]:
    """Bot va Dispatcher obyektlarini yaratadi."""
    dp = Dispatcher()
    dp.include_router(router)

    if not BOT_TOKEN or BOT_TOKEN.startswith("1234567890:"):
        logger.warning(
            "BOT_TOKEN o'rnatilmagan yoki namuna qiymatda. Bot polling ishga tushirilmaydi."
        )
        return None, dp

    bot = Bot(
        token=BOT_TOKEN,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML),
    )
    return bot, dp
