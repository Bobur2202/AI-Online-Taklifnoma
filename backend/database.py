import os
import secrets
import string
from datetime import datetime, timezone
from typing import Any, Optional

import aiosqlite
from dotenv import load_dotenv

load_dotenv()

_default_db = "/tmp/taklifnoma.db" if os.getenv("VERCEL") else "taklifnoma.db"
DATABASE_PATH = os.getenv("DATABASE_PATH") or _default_db


def generate_unique_slug(length: int = 8) -> str:
    """Taklifnoma uchun qisqa va noyob URL identifikator (slug) yaratadi."""
    alphabet = string.ascii_lowercase + string.digits
    return "".join(secrets.choice(alphabet) for _ in range(length))


async def init_db() -> None:
    """Ma'lumotlar bazasi jadvallarini yaratadi (agar mavjud bo'lmasa)."""
    async with aiosqlite.connect(DATABASE_PATH) as db:
        await db.execute("PRAGMA foreign_keys = ON;")

        await db.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                telegram_id INTEGER PRIMARY KEY,
                username TEXT,
                full_name TEXT,
                created_at TEXT NOT NULL
            )
            """
        )

        await db.execute(
            """
            CREATE TABLE IF NOT EXISTS invitations (
                id TEXT PRIMARY KEY,
                owner_telegram_id INTEGER NOT NULL,
                event_type TEXT NOT NULL,
                language TEXT NOT NULL,
                title_names TEXT NOT NULL,
                event_datetime TEXT NOT NULL,
                venue_name TEXT NOT NULL,
                map_url TEXT,
                design_style TEXT NOT NULL,
                extra_note TEXT,
                photo_data TEXT,
                html_content TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
            """
        )

        # Mavjud jadvalda photo_data ustuni bo'lmasa, qo'shib qo'yamiz
        cursor = await db.execute("PRAGMA table_info(invitations)")
        columns = [row[1] for row in await cursor.fetchall()]
        if "photo_data" not in columns:
            await db.execute("ALTER TABLE invitations ADD COLUMN photo_data TEXT")

        await db.execute(
            """
            CREATE TABLE IF NOT EXISTS rsvps (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                invite_id TEXT NOT NULL,
                guest_name TEXT NOT NULL,
                status TEXT NOT NULL,
                guests_count INTEGER DEFAULT 1,
                message TEXT,
                created_at TEXT NOT NULL,
                FOREIGN KEY (invite_id) REFERENCES invitations(id) ON DELETE CASCADE
            )
            """
        )

        await db.commit()


async def upsert_user(
    telegram_id: int,
    username: Optional[str] = None,
    full_name: Optional[str] = None,
) -> None:
    """Foydalanuvchini bazaga qo'shadi yoki ma'lumotlarini yangilaydi."""
    now = datetime.now(timezone.utc).isoformat()
    async with aiosqlite.connect(DATABASE_PATH) as db:
        await db.execute(
            """
            INSERT INTO users (telegram_id, username, full_name, created_at)
            VALUES (?, ?, ?, ?)
            ON CONFLICT(telegram_id) DO UPDATE SET
                username = COALESCE(excluded.username, users.username),
                full_name = COALESCE(excluded.full_name, users.full_name)
            """,
            (telegram_id, username, full_name, now),
        )
        await db.commit()


async def create_invitation(
    owner_telegram_id: int,
    event_type: str,
    language: str,
    title_names: str,
    event_datetime: str,
    venue_name: str,
    map_url: Optional[str],
    design_style: str,
    extra_note: Optional[str],
    html_content: str,
    invite_id: Optional[str] = None,
    photo_data: Optional[str] = None,
) -> str:
    """Yangi taklifnomani bazaga saqlaydi va noyob ID qaytaradi."""
    now = datetime.now(timezone.utc).isoformat()
    slug = invite_id or generate_unique_slug()

    async with aiosqlite.connect(DATABASE_PATH) as db:
        # Agar tasodifan mavjud bo'lsa, yangi slug generatsiya qilamiz
        while True:
            cursor = await db.execute(
                "SELECT 1 FROM invitations WHERE id = ?", (slug,)
            )
            exists = await cursor.fetchone()
            if not exists:
                break
            slug = generate_unique_slug()

        await db.execute(
            """
            INSERT INTO invitations (
                id, owner_telegram_id, event_type, language, title_names,
                event_datetime, venue_name, map_url, design_style,
                extra_note, photo_data, html_content, created_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                slug,
                owner_telegram_id,
                event_type,
                language,
                title_names,
                event_datetime,
                venue_name,
                map_url,
                design_style,
                extra_note,
                photo_data,
                html_content,
                now,
            ),
        )
        await db.commit()

    return slug


async def get_invitation(invite_id: str) -> Optional[dict[str, Any]]:
    """ID bo'yicha taklifnoma ma'lumotlarini qaytaradi."""
    async with aiosqlite.connect(DATABASE_PATH) as db:
        db.row_factory = aiosqlite.Row
        cursor = await db.execute(
            "SELECT * FROM invitations WHERE id = ?", (invite_id,)
        )
        row = await cursor.fetchone()
        return dict(row) if row else None


async def get_user_invitations(telegram_id: int) -> list[dict[str, Any]]:
    """Foydalanuvchining barcha taklifnomalarini qaytaradi."""
    async with aiosqlite.connect(DATABASE_PATH) as db:
        db.row_factory = aiosqlite.Row
        cursor = await db.execute(
            """
            SELECT id, event_type, language, title_names, event_datetime,
                   venue_name, design_style, created_at
            FROM invitations
            WHERE owner_telegram_id = ?
            ORDER BY created_at DESC
            """,
            (telegram_id,),
        )
        rows = await cursor.fetchall()
        return [dict(row) for row in rows]


async def create_rsvp(
    invite_id: str,
    guest_name: str,
    status: str,
    guests_count: int = 1,
    message: Optional[str] = None,
) -> int:
    """Mehmonning RSVP javobini bazaga yozadi."""
    now = datetime.now(timezone.utc).isoformat()
    async with aiosqlite.connect(DATABASE_PATH) as db:
        cursor = await db.execute(
            """
            INSERT INTO rsvps (invite_id, guest_name, status, guests_count, message, created_at)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (invite_id, guest_name, status, guests_count, message, now),
        )
        await db.commit()
        return cursor.lastrowid or 0


async def get_invitation_rsvps(invite_id: str) -> list[dict[str, Any]]:
    """Taklifnomaga kelgan barcha RSVP javoblarni qaytaradi."""
    async with aiosqlite.connect(DATABASE_PATH) as db:
        db.row_factory = aiosqlite.Row
        cursor = await db.execute(
            """
            SELECT id, guest_name, status, guests_count, message, created_at
            FROM rsvps
            WHERE invite_id = ?
            ORDER BY created_at DESC
            """,
            (invite_id,),
        )
        rows = await cursor.fetchall()
        return [dict(row) for row in rows]


async def delete_invitation(invite_id: str, owner_telegram_id: int) -> bool:
    """Taklifnomani egasining Telegram ID si bo'yicha o'chiradi."""
    async with aiosqlite.connect(DATABASE_PATH) as db:
        await db.execute("PRAGMA foreign_keys = ON;")
        cursor = await db.execute(
            "DELETE FROM invitations WHERE id = ? AND owner_telegram_id = ?",
            (invite_id, owner_telegram_id),
        )
        await db.commit()
        return cursor.rowcount > 0
