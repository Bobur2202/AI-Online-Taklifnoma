# ✨ AI Taklifnoma — Telegram Bot & Mini App

Sun'iy intellekt (**Google Gemini `gemini-2.5-flash`**) yordamida bir necha soniyada premium onlayn taklifnomalar (to'y, nikoh, tug'ilgan kun, yubiley) yaratuvchi to'liq **Telegram Bot + Telegram Mini App** loyihasi.

## 📁 Loyiha tuzilishi

```text
taklifnoma-ai/
├── backend/
│   ├── __init__.py
│   ├── main.py          # FastAPI server, API endpointlar va taklifnoma sahifasi
│   ├── bot.py           # aiogram 3.x bot (/start, Mini App tugmasi, RSVP bildirishnomalar)
│   ├── ai_service.py    # Gemini API orqali bitta faylli premium HTML generatsiya
│   └── database.py      # SQLite (aiosqlite) ma'lumotlar bazasi
├── frontend/
│   ├── index.html       # Telegram Mini App UI (qadam-baqadam forma)
│   ├── style.css        # Telegram dark/light mavzusiga moslashuvchi mobil dizayn
│   └── app.js           # Telegram WebApp SDK va API bilan ishlash
├── requirements.txt
├── .env.example
└── README.md
```

## 🚀 Lokal kompyuterda ishga tushirish

### 1. Virtual muhit (venv) yaratish va kutubxonalarni o'rnatish

```bash
cd taklifnoma-ai
python -m venv .venv
```

**Windows (PowerShell):**
```powershell
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

**macOS / Linux:**
```bash
source .venv/bin/activate
pip install -r requirements.txt
```

### 2. `.env` faylini sozlash

`.env.example` faylidan nusxa olib `.env` yarating:

```bash
cp .env.example .env
```

`.env` ichiga quyidagilarni kiriting:
- `BOT_TOKEN` — Telegram'da `@BotFather` orqali olingan bot tokeni.
- `GEMINI_API_KEY` — [Google AI Studio](https://aistudio.google.com/apikey) dan olingan API kalit.
- `BASE_URL` — Serveringizning tashqi HTTPS manzili (Telegram Mini App faqat **HTTPS** manzillar bilan ishlaydi).

### 3. Server va Telegram Botni ishga tushirish

FastAPI va `aiogram` bot bitta jarayonda parallel ishlaydi:

```bash
uvicorn backend.main:app --host 0.0.0.0 --port 8000 --reload
```

### 4. Lokal test uchun HTTPS tunnel (ngrok yoki cloudflared)

Telegram Mini App `http://localhost:8000` ni ochmaydi, shu sababli lokal kompyuterda **ngrok** (yoki **Cloudflare Tunnel**) ishlatish kerak:

```bash
ngrok http 8000
```

Ngrok bergan `https://xxxx.ngrok-free.app` manzilini `.env` faylidagi `BASE_URL=` ga yozing va serverni qayta ishga tushiring.

### 5. Telegram'da tekshirish

1. Botga `/start` yuboring.
2. **"✨ Taklifnoma yaratish"** tugmasini bosing — Mini App ochiladi.
3. Tadbir ma'lumotlarini kiriting va **Yaratish** tugmasini bosing.
4. Tayyor havolani ochib ko'ring va RSVP formasini to'ldirib yuboring — darhol Telegramingizga bildirishnoma keladi!

## 🔌 Asosiy API Endpointlar

- `GET /webapp/` — Telegram Mini App interfeysi
- `POST /api/generate` — AI yordamida taklifnoma HTML generatsiya qilish va bazaga saqlash
- `GET /invite/{invite_id}` — Tayyor taklifnomani brauzerda ko'rsatish (`HTMLResponse`)
- `POST /api/rsvp/{invite_id}` — Mehmon javobini saqlash va egasiga Telegram bildirishnoma yuborish
- `GET /health` — Server holatini tekshirish
