import asyncio
import base64
import contextlib
import logging
import os
import sys
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Optional

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from aiogram.types import Update
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse, RedirectResponse, Response
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from backend.ai_service import generate_invitation_html
from backend.bot import create_bot_and_dispatcher, notify_owner_rsvp
from backend.database import (
    create_invitation,
    create_rsvp,
    delete_invitation,
    generate_unique_slug,
    get_invitation,
    get_invitation_rsvps,
    get_user_invitations,
    init_db,
)

load_dotenv()

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)
logger = logging.getLogger(__name__)

_vercel_url = os.getenv("VERCEL_URL")
_default_base = f"https://{_vercel_url}" if _vercel_url else "http://localhost:8000"
BASE_URL = (os.getenv("BASE_URL") or _default_base).rstrip("/")
IS_VERCEL = bool(os.getenv("VERCEL"))
FRONTEND_DIR = ROOT_DIR / "frontend"

_db_initialized = False


async def ensure_db_initialized() -> None:
    """Serverless muhitda lifespan chaqirilmasa ham baza tayyor bo'lishini kafolatlaydi."""
    global _db_initialized
    if not _db_initialized:
        await init_db()
        _db_initialized = True


def get_bot_and_dp(fastapi_app: FastAPI):
    """Bot va Dispatcher obyektlarini xavfsiz oladi (lazy fallback bilan)."""
    bot = getattr(fastapi_app.state, "bot", None)
    dp = getattr(fastapi_app.state, "dp", None)
    if bot is None or dp is None:
        bot, dp = create_bot_and_dispatcher()
        fastapi_app.state.bot = bot
        fastapi_app.state.dp = dp
    return bot, dp


class GenerateRequest(BaseModel):
    telegram_id: int = Field(default=0, description="Foydalanuvchining Telegram ID si")
    event_type: str = Field(..., min_length=2, max_length=100)
    language: str = Field(default="O'zbek", min_length=2, max_length=50)
    title_names: str = Field(..., min_length=2, max_length=150)
    event_datetime: str = Field(..., min_length=4, max_length=60)
    venue_name: str = Field(..., min_length=2, max_length=200)
    map_url: Optional[str] = Field(default=None, max_length=500)
    design_style: str = Field(default="Atirgul muhabbati", min_length=2, max_length=80)
    extra_note: Optional[str] = Field(default=None, max_length=1000)
    program_schedule: Optional[str] = Field(default=None, max_length=1200)
    music_style: str = Field(default="Romantik pianino", max_length=80)
    photo_data: Optional[str] = Field(default=None, max_length=1_500_000)


class GenerateResponse(BaseModel):
    invite_id: str
    url: str


class RSVPRequest(BaseModel):
    guest_name: str = Field(..., min_length=1, max_length=120)
    status: str = Field(..., min_length=2, max_length=30)
    guests_count: int = Field(default=1, ge=1, le=20)
    message: Optional[str] = Field(default=None, max_length=500)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Server ishga tushganda bazani tayyorlaydi va Telegram botni parallel ishga tushiradi."""
    await init_db()
    logger.info("SQLite ma'lumotlar bazasi tayyor.")

    bot, dp = create_bot_and_dispatcher()
    app.state.bot = bot
    app.state.dp = dp
    polling_task: Optional[asyncio.Task] = None

    if bot is not None and not IS_VERCEL:
        logger.info("Telegram bot polling rejimida ishga tushirilmoqda...")
        polling_task = asyncio.create_task(
            dp.start_polling(bot, handle_signals=False)
        )
    elif IS_VERCEL:
        logger.info("Vercel serverless rejimi: Telegram bot webhook orqali ishlaydi.")
    else:
        logger.warning("Telegram bot ishga tushirilmadi (BOT_TOKEN tekshiring).")

    try:
        yield
    finally:
        if polling_task is not None:
            polling_task.cancel()
            with contextlib.suppress(asyncio.CancelledError):
                await polling_task
        if bot is not None:
            await bot.session.close()
        logger.info("Server va Telegram bot to'xtatildi.")


app = FastAPI(
    title="AI Taklifnoma — Telegram Bot & Mini App API",
    version="1.0.0",
    lifespan=lifespan,
)

# CORS sozlamalari (Telegram WebApp va tashqi so'rovlar uchun)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mini App statik fayllarini /webapp ostida ulash
if FRONTEND_DIR.exists():
    app.mount(
        "/webapp",
        StaticFiles(directory=str(FRONTEND_DIR), html=True),
        name="webapp",
    )


@app.get("/", include_in_schema=False)
async def root():
    return RedirectResponse(url="/webapp/")


@app.get("/health")
async def health_check():
    return {"status": "ok", "vercel": IS_VERCEL}


@app.post("/api/webhook")
async def telegram_webhook(request: Request):
    """Vercel serverless muhitida Telegram yangilanishlarini webhook orqali qabul qiladi."""
    await ensure_db_initialized()
    bot, dp = get_bot_and_dp(request.app)
    if bot is None or dp is None:
        raise HTTPException(status_code=503, detail="Bot sozlanmagan (BOT_TOKEN tekshiring)")

    data = await request.json()
    update = Update.model_validate(data, context={"bot": bot})
    await dp.feed_update(bot, update)
    return {"ok": True}


@app.get("/api/setup-webhook")
async def setup_webhook(request: Request):
    """Telegram bot uchun webhook manzilini bir marta bosishda o'rnatadi."""
    bot, _ = get_bot_and_dp(request.app)
    if bot is None:
        raise HTTPException(status_code=503, detail="Bot sozlanmagan (BOT_TOKEN tekshiring)")

    scheme = request.headers.get("x-forwarded-proto", request.url.scheme)
    host = request.headers.get("host")
    base = f"{scheme}://{host}" if host else BASE_URL
    webhook_url = f"{base}/api/webhook"
    await bot.set_webhook(webhook_url)
    return {"ok": True, "webhook_url": webhook_url}


@app.post("/api/generate", response_model=GenerateResponse)
async def api_generate_invitation(payload: GenerateRequest, request: Request):
    """Mini App'dan ma'lumotlarni qabul qilib, AI orqali HTML taklifnoma yaratadi."""
    await ensure_db_initialized()
    invite_id = generate_unique_slug(8)

    has_photo = bool(payload.photo_data and payload.photo_data.startswith("data:image/"))

    try:
        html_content = await generate_invitation_html(
            invite_id=invite_id,
            event_type=payload.event_type.strip(),
            language=payload.language.strip(),
            title_names=payload.title_names.strip(),
            event_datetime=payload.event_datetime.strip(),
            venue_name=payload.venue_name.strip(),
            map_url=payload.map_url.strip() if payload.map_url else None,
            design_style=payload.design_style.strip(),
            extra_note=payload.extra_note.strip() if payload.extra_note else None,
            program_schedule=payload.program_schedule.strip() if payload.program_schedule else None,
            music_style=payload.music_style.strip(),
            has_photo=has_photo,
        )
    except Exception as exc:
        logger.error("AI generatsiya xatosi: %s", exc)
        raise HTTPException(
            status_code=502,
            detail=f"Taklifnoma yaratishda AI xatosi yuz berdi: {exc}",
        ) from exc

    try:
        saved_id = await create_invitation(
            owner_telegram_id=payload.telegram_id,
            event_type=payload.event_type.strip(),
            language=payload.language.strip(),
            title_names=payload.title_names.strip(),
            event_datetime=payload.event_datetime.strip(),
            venue_name=payload.venue_name.strip(),
            map_url=payload.map_url.strip() if payload.map_url else None,
            design_style=payload.design_style.strip(),
            extra_note=payload.extra_note.strip() if payload.extra_note else None,
            html_content=html_content,
            invite_id=invite_id,
            photo_data=payload.photo_data if has_photo else None,
        )
    except Exception as exc:
        logger.error("Bazaga saqlashda xatolik: %s", exc)
        raise HTTPException(
            status_code=500,
            detail="Taklifnomani bazaga saqlashda xatolik yuz berdi.",
        ) from exc

    # Agar request orqali host kelsa va BASE_URL default bo'lsa, dinamik aniqlash ham mumkin
    base = BASE_URL
    if base == "http://localhost:8000" and request.headers.get("host"):
        scheme = request.headers.get("x-forwarded-proto", request.url.scheme)
        base = f"{scheme}://{request.headers['host']}"

    return GenerateResponse(
        invite_id=saved_id,
        url=f"{base}/invite/{saved_id}",
    )


@app.get("/invite/{invite_id}", response_class=HTMLResponse)
async def view_invitation(invite_id: str):
    """Taklifnomaning HTML kodini brauzerga qaytaradi."""
    await ensure_db_initialized()
    try:
        invitation = await get_invitation(invite_id)
    except Exception as exc:
        logger.error("Taklifnomani o'qishda xatolik: %s", exc)
        raise HTTPException(status_code=500, detail="Server xatosi") from exc

    if not invitation:
        return HTMLResponse(
            status_code=404,
            content="""
            <!DOCTYPE html>
            <html lang="uz">
            <head>
                <meta charset="UTF-8" />
                <meta name="viewport" content="width=device-width, initial-scale=1.0" />
                <title>Taklifnoma topilmadi</title>
                <style>
                    body {
                        font-family: system-ui, -apple-system, sans-serif;
                        background: #0f1117; color: #f5f5f5;
                        display: flex; align-items: center; justify-content: center;
                        min-height: 100vh; margin: 0; text-align: center; padding: 24px;
                    }
                    .box { max-width: 380px; }
                    h1 { font-size: 24px; margin-bottom: 10px; color: #e5b869; }
                    p { color: #a1a1aa; line-height: 1.5; }
                </style>
            </head>
            <body>
                <div class="box">
                    <h1>Taklifnoma topilmadi</h1>
                    <p>Ushbu havola eskirgan yoki noto'g'ri kiritilgan bo'lishi mumkin.</p>
                </div>
            </body>
            </html>
            """,
        )

    return HTMLResponse(content=invitation["html_content"], status_code=200)


@app.get("/invite/{invite_id}/photo")
async def view_invitation_photo(invite_id: str):
    """Taklifnoma uchun yuklangan rasmni qaytaradi."""
    invitation = await get_invitation(invite_id)
    if not invitation or not invitation.get("photo_data"):
        raise HTTPException(status_code=404, detail="Rasm topilmadi")

    raw = invitation["photo_data"]
    try:
        header, b64_data = raw.split(",", 1)
        mime_type = header.split(";")[0].replace("data:", "") or "image/jpeg"
        img_bytes = base64.b64decode(b64_data)
        return Response(content=img_bytes, media_type=mime_type)
    except Exception as exc:
        logger.error("Rasmni dekodlashda xatolik: %s", exc)
        raise HTTPException(status_code=500, detail="Rasmni o'qishda xatolik") from exc


@app.post("/api/rsvp/{invite_id}")
async def submit_rsvp(invite_id: str, payload: RSVPRequest, request: Request):
    """Mehmonning RSVP javobini saqlaydi va taklifnoma egasiga Telegram orqali xabar yuboradi."""
    await ensure_db_initialized()
    try:
        invitation = await get_invitation(invite_id)
    except Exception as exc:
        logger.error("RSVP uchun taklifnomani tekshirishda xatolik: %s", exc)
        raise HTTPException(status_code=500, detail="Server xatosi") from exc

    if not invitation:
        raise HTTPException(status_code=404, detail="Taklifnoma topilmadi")

    try:
        rsvp_id = await create_rsvp(
            invite_id=invite_id,
            guest_name=payload.guest_name.strip(),
            status=payload.status.strip(),
            guests_count=payload.guests_count,
            message=payload.message.strip() if payload.message else None,
        )
    except Exception as exc:
        logger.error("RSVP bazaga yozishda xatolik: %s", exc)
        raise HTTPException(
            status_code=500, detail="Javobni saqlashda xatolik yuz berdi."
        ) from exc

    owner_id = invitation.get("owner_telegram_id", 0)
    if owner_id and owner_id > 0:
        bot, _ = get_bot_and_dp(request.app)
        await notify_owner_rsvp(
            bot=bot,
            owner_telegram_id=owner_id,
            title_names=invitation["title_names"],
            guest_name=payload.guest_name.strip(),
            status=payload.status.strip(),
            guests_count=payload.guests_count,
            guest_message=payload.message,
        )

    return {
        "ok": True,
        "rsvp_id": rsvp_id,
        "message": "Javobingiz muvaffaqiyatli yuborildi!",
    }


@app.get("/api/rsvp/{invite_id}")
async def list_rsvps(invite_id: str):
    """Taklifnomaga kelgan mehmon javoblari va tilaklarini qaytaradi."""
    await ensure_db_initialized()
    invitation = await get_invitation(invite_id)
    if not invitation:
        raise HTTPException(status_code=404, detail="Taklifnoma topilmadi")
    rsvps = await get_invitation_rsvps(invite_id)
    return {"invite_id": invite_id, "rsvps": rsvps}


@app.get("/api/my-invitations/{telegram_id}")
async def list_my_invitations(telegram_id: int, request: Request):
    """Foydalanuvchining barcha taklifnomalarini va RSVP sonini qaytaradi."""
    await ensure_db_initialized()
    invites = await get_user_invitations(telegram_id)

    scheme = request.headers.get("x-forwarded-proto", request.url.scheme)
    host = request.headers.get("host")
    base = f"{scheme}://{host}" if host else BASE_URL

    enriched = []
    for inv in invites:
        rsvps = await get_invitation_rsvps(inv["id"])
        going_count = sum(
            r.get("guests_count", 1)
            for r in rsvps
            if str(r.get("status", "")).lower() in {"going", "boraman", "yes", "attending"}
        )
        enriched.append(
            {
                **inv,
                "url": f"{base}/invite/{inv['id']}",
                "rsvp_total": len(rsvps),
                "going_guests": going_count,
                "rsvps": rsvps,
            }
        )
    return {"invitations": enriched}


@app.delete("/api/invitations/{invite_id}")
async def remove_invitation(invite_id: str, telegram_id: int = 0):
    """Taklifnomani o'chiradi."""
    await ensure_db_initialized()
    deleted = await delete_invitation(invite_id, telegram_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Taklifnoma topilmadi yoki ruxsat yo'q")
    return {"ok": True}
