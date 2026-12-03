import asyncio
import logging
import os
import re
import time
from typing import Optional

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

logger = logging.getLogger(__name__)

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
MODEL_NAME = os.getenv("GEMINI_MODEL") or "gemini-3.8-flash"

STYLE_DESCRIPTIONS = {
    "Atirgul muhabbati": (
        "Vibrant romantic rose & blush aesthetic: radiant rose pink (#E11D48), soft sakura blush (#FFF1F5), "
        "warm champagne gold (#F59E0B), deep berry ink (#2D1221), floating petal/heart CSS particles, "
        "Playfair Display & Plus Jakarta Sans fonts, joyful and deeply affectionate mood."
    ),
    "Shampan va Marjon": (
        "Sunlit coral & champagne warmth: glowing coral (#FB7185), warm peach (#FFEDD5), "
        "champagne gold (#D97706), creamy ivory cards, uplifting celebratory glow, "
        "Cormorant Garamond & Plus Jakarta Sans fonts."
    ),
    "Tungi romantika": (
        "Velvet midnight romance: deep cherry-bordeaux (#3B071E), starry obsidian (#130714), "
        "luminous neon-rose (#F43F5E) and soft gold (#FBBF24) accents, twinkling starlight CSS particles, "
        "glassmorphism cards, Cinzel & Montserrat fonts."
    ),
    "Bahoriy bog'": (
        "Dreamy spring garden: soft blossom pink (#FBCFE8), gentle lavender (#DDD6FE), "
        "fresh cream (#FFFDF9), plum ink (#3B1D38), delicate botanical SVG florals, "
        "Cormorant Garamond & Plus Jakarta Sans fonts."
    ),
    "Oltin klassika": (
        "Luxury champagne gold (#D4AF37), warm ivory (#FAF6EE), deep espresso (#2C221E), "
        "classic serif typography (Playfair Display & Cormorant Garamond), delicate gold borders, "
        "flourish dividers, timeless royal wedding aesthetic."
    ),
    "Zamonaviy milliy": (
        "Modern Uzbek national luxury: deep royal sapphire/emerald accents (#0F3D3E, #1B4965) "
        "paired with warm gold (#D4AF37) and pearl cream (#FBF8F1), subtle geometric/ikat-inspired "
        "SVG ornamental borders, Cinzel & Plus Jakarta Sans fonts."
    ),
    "Minimalist oq": (
        "Ultra-clean editorial minimalism: pure white (#FFFFFF), soft alabaster (#F6F5F2), "
        "charcoal ink (#1C1C1C), muted sage/taupe accents (#8C857B), generous whitespace, "
        "Bodoni Moda & Inter fonts, refined hairline borders."
    ),
    "Zumrad hashamat": (
        "Deep emerald velvet (#082920), antique gold foil (#D8B45E), soft cream (#F5EFE2), "
        "botanical gold leaf SVG accents, Cormorant Garamond & Montserrat fonts, opulent gala vibe."
    ),
    "Tungi VIP": (
        "Midnight obsidian (#0A0C12), dark slate glassmorphism cards, rose-gold & champagne (#E5B869), "
        "subtle glowing radial gradients, Cinzel & Montserrat fonts, exclusive evening VIP gala."
    ),
    "Teatr afishasi": (
        "Grand Theatrical Playbill / '4-Act Premiere' aesthetic: deep velvet bordeaux curtains (#4A0816), "
        "warm spotlight gold (#F5C451), cream playbill paper (#FAF3E3), Playfair Display & Cinzel fonts. "
        "Style the Opening Screen as parting velvet theater curtains, format the Event Program as 'Acts / Pardalar' "
        "(I, II, III, IV), and style the Guestbook as 'Critics & Guests Reviews'."
    ),
    "Aviachipta": (
        "Luxury Boarding Pass / Flight Departure Board aesthetic: crisp ivory ticket card (#FDFBF7) on "
        "deep navy slate (#0F172A), aviation gold (#D97706), perforated ticket divider, barcode SVG, "
        "monospacedeparture board styling for the Event Program, and a 'Passport Stamp / Visa' animation on RSVP."
    ),
    "Sehrli sandiq": (
        "Enchanted Jewelry Chest reveal: royal magenta-rose (#9D174D) and antique gold (#F59E0B) treasure box "
        "opening screen with glowing sparkles, revealing golden rings/scroll inside, warm blush cards (#FFF1F5), "
        "Cormorant Garamond & Plus Jakarta Sans fonts."
    ),
    "Sevgi maktubi": (
        "Intimate Love Letter Date aesthetic: warm parchment cream (#FFF9F5), deep crimson wax seal (#BE123C), "
        "soft blush rose (#FFE4E6), handwritten cursive accents (Great Vibes / Dancing Script + Plus Jakarta Sans), "
        "envelope opening reveal and floating rose petals."
    ),
    "Tungi yulduzlar": (
        "Starry Midnight Date aesthetic: deep cosmic violet-black (#0F0720), glowing neon-pink (#EC4899) and "
        "soft starlight gold (#FDE047), twinkling CSS stars, glassmorphism cards, dreamy evening walk mood."
    ),
    "Qahva va Quyosh": (
        "Cozy Coffee & Sunshine Date aesthetic: warm latte cream (#FEF3C7), caramel amber (#D97706), "
        "espresso ink (#451A03), sunlit morning glow, minimalist cafe menu style cards for date plan."
    ),
    "Kino oqshomi": (
        "Retro Cinema Date Night aesthetic: velvet cinema red (#991B1B), dark charcoal (#18181B), "
        "marquee warm gold (#FBBF24), vintage movie ticket perforation dividers, 'Now Showing: Our Date' hero."
    ),
    "Sakura bog'i": (
        "Dreamy Sakura Blossom Date aesthetic: soft sakura pink (#FDF2F8), petal rose (#F472B6), "
        "gentle lavender (#C084FC), floating cherry blossom petals CSS animation, poetic and tender vibe."
    ),
    "Sirli syurpriz": (
        "Mystery Gift Surprise Date aesthetic: vibrant fuchsia-rose (#BE185D), sparkling gold ribbon (#FBBF24), "
        "pulsing heartbeat gift reveal on Opening Screen, playful and exciting romantic surprise."
    ),
}

SYSTEM_PROMPT = """You are a world-class luxury digital invitation designer and senior front-end engineer.
Your task is to generate a COMPLETE, SELF-CONTAINED, SINGLE-FILE HTML5 invitation page.

STRICT OUTPUT RULES:
1. Return ONLY raw HTML code starting with `<!DOCTYPE html>` and ending with `</html>`.
2. Do NOT wrap the output in markdown code blocks (no ```html or ```). Do NOT add any explanations before or after the HTML.
3. All CSS must be inside `<style>` tags in `<head>`, and all JavaScript must be inside `<script>` tags before `</body>`.
4. Use Google Fonts via `<link>` in `<head>` matching the requested design style.

DESIGN & UX REQUIREMENTS (MOBILE-FIRST 9:16):
1. Layout: Mobile-first 9:16 vertical experience (`max-width: 430px; margin: 0 auto; min-height: 100vh;`). On desktop screens, center the 430px card with a subtle dark/neutral outer backdrop and soft shadow so it looks like a premium mobile invitation.
2. Opening Screen (Kirish animatsiyasi):
   - Fullscreen overlay (`position: fixed; inset: 0; z-index: 9999;`) with an elegant wax-seal / envelope / luxury curtain reveal.
   - Displays the hero names/event title and an interactive "Open / Ochish / Открыть" button (in the requested language).
   - Clicking the button smoothly animates the overlay away (fade + scale/curtain split) and reveals the main invitation with floating subtle sparkle/petal CSS particles.
3. Hero Section:
   - Event type badge, main protagonist names in large expressive typography, decorative SVG divider, date & time highlight.
4. Real-Time Countdown Timer:
   - Live JavaScript countdown to the exact `event_datetime` (Days, Hours, Minutes, Seconds) in localized labels.
   - If the date has already passed, show a graceful celebratory message in the requested language.
5. Event Details & Map Button:
   - Clearly formatted date, time, venue name, and optional personal note/wish.
   - If a map URL is provided, render a prominent, stylish "Open Map / Xaritada ko'rish / Открыть карту" button (`target="_blank" rel="noopener noreferrer"`).
6. Scroll Animations:
   - Use `IntersectionObserver` to smoothly reveal sections (`.reveal` -> `.visible` with fade-in and translateY) as the user scrolls.
7. Interactive RSVP Form (MANDATORY):
   - Include a clean, luxurious RSVP section with:
     - Guest Full Name input (`required`)
     - Attendance choice (`going` = "Boraman" / "Приду" / "Will Attend" vs `not_going` = "Borolmayman" / "Не смогу" / "Cannot Attend")
     - Optional Guest Count selector (1 to 5)
     - Optional Wish / Message textarea
     - Submit button with loading state
   - On form submit, send a real `fetch` POST request to `/api/rsvp/{INVITE_ID}` with JSON body:
     ```json
     {
       "guest_name": "...",
       "status": "going" | "not_going",
       "guests_count": 1,
       "message": "..."
     }
     ```
   - Handle `response.ok` by replacing or updating the form area with a beautiful thank-you confirmation message in the requested language. Handle errors gracefully with an alert/inline message.
8. Language Consistency:
   - Every single visible text (opening button, headings, countdown labels: Days/Hours/Min/Sec, map button, RSVP labels, thank-you message, footer) MUST be written naturally in the requested language (`O'zbek`, `Rus`, or `Ingliz`).
9. Background Music Player (Real MP3 Audio):
   - When a music file URL is provided, include `<audio id="bgMusic" loop preload="auto" src="MUSIC_SRC"></audio>` and a sleek floating music toggle button (`🎵`) in the top-right corner.
   - Start playing `bgMusic.play().catch(() => {})` automatically when the user clicks the Opening Screen button, and let the floating `🎵` button toggle play/pause cleanly.
   - NEVER use Web Audio API oscillators or beep sounds!
10. Mini-Calendar & "Add to Calendar" Button:
   - Render a clean monthly mini-calendar widget (via JS from `event_datetime`) highlighting the exact event day with a glowing circle.
   - Below it, include an "Add to Calendar / Kalendarga qo'shish / Добавить в календарь" button linking to Google Calendar (`https://calendar.google.com/calendar/render?action=TEMPLATE&...`).
11. Event Program / Timeline:
   - Include a stylish vertical timeline section ("Tadbir dasturi / Program / Программа дня") showing key moments with times.
12. Personalized Guest Greeting (`?guest=` URL param):
   - In JS, read `const guest = new URLSearchParams(window.location.search).get('guest')`.
   - If `guest` is present, display a warm personalized greeting on the Opening Screen and Hero section (e.g. `"Hurmatli " + guest + "!"` / `"Дорогой(ая) " + guest + "!"` / `"Dear " + guest + "!"`) and prefill the RSVP name input with `guest`.
13. Dual Map Buttons (Google Maps & Yandex Maps):
   - In the location section, if `map_url` is provided show the primary map button; ALSO provide side-by-side "Google Maps" (`https://www.google.com/maps/search/?api=1&query=...`) and "Yandex Maps" (`https://yandex.com/maps/?text=...`) buttons using the venue name so guests can choose their preferred navigator.
14. Quick Wish Chips & Live Guestbook ("Tilaklar kitobi"):
   - Above the RSVP message textarea, render 3 clickable quick-wish chip buttons in the requested language so guests can fill a warm wish in 1 tap.
   - Below the RSVP form, include a "Tilaklar kitobi / Guestbook / Книга пожеланий" section that fetches `GET /api/rsvp/{INVITE_ID}` on load and renders recent guest wishes as stylish cards (filtering items with non-empty `message`).
15. Reliability:
   - Do NOT rely on external image URLs (except `/invite/{INVITE_ID}/photo` ONLY when explicitly instructed that a photo was uploaded). Use pure CSS gradients, SVG ornaments, glassmorphism, and typography for a guaranteed 100% crisp visual result.
"""


def clean_html_response(raw_text: str) -> str:
    """AI qaytargan matndan markdown kod bloklarini olib tashlab, toza HTML ajratib oladi."""
    text = raw_text.strip()

    # ```html ... ``` yoki ``` ... ``` bloklarini tozalash
    fence_match = re.search(r"```(?:html)?\s*(<!DOCTYPE[\s\S]*?</html>)\s*```", text, re.IGNORECASE)
    if fence_match:
        return fence_match.group(1).strip()

    text = re.sub(r"^```(?:html)?\s*", "", text, flags=re.IGNORECASE)
    text = re.sub(r"\s*```$", "", text)

    # <!DOCTYPE html> yoki <html dan boshlab </html> gacha ajratish
    doc_match = re.search(r"(<!DOCTYPE\s+html[\s\S]*?</html>)", text, re.IGNORECASE)
    if doc_match:
        return doc_match.group(1).strip()

    html_match = re.search(r"(<html[\s\S]*?</html>)", text, re.IGNORECASE)
    if html_match:
        return "<!DOCTYPE html>\n" + html_match.group(1).strip()

    return text.strip()


def _call_gemini_sync(user_prompt: str) -> str:
    """Gemini API ga sinxron so'rov yuboradi (vaqtinchalik 503/429 da qayta urinadi)."""
    if not GEMINI_API_KEY:
        raise RuntimeError("GEMINI_API_KEY muhit o'zgaruvchisi topilmadi (.env faylni tekshiring).")

    client = genai.Client(api_key=GEMINI_API_KEY)
    models_to_try = [MODEL_NAME]
    if MODEL_NAME != "gemini-2.5-flash":
        models_to_try.append("gemini-2.5-flash")

    last_error: Optional[Exception] = None
    for model_name in models_to_try:
        for attempt in range(2):
            try:
                response = client.models.generate_content(
                    model=model_name,
                    contents=user_prompt,
                    config=types.GenerateContentConfig(
                        system_instruction=SYSTEM_PROMPT,
                        temperature=0.75,
                        max_output_tokens=8192,
                    ),
                )
                if response and response.text:
                    return response.text
                last_error = RuntimeError("Gemini API bo'sh javob qaytardi.")
            except Exception as exc:
                last_error = exc
                err_str = str(exc)
                # 503/429 bo'lsa 1.5 soniya kutib qayta urinamiz
                if ("503" in err_str or "429" in err_str or "UNAVAILABLE" in err_str) and attempt == 0:
                    time.sleep(1.5)
                    continue
                # 404 NOT_FOUND bo'lsa keyingi modelga o'tamiz
                if "404" in err_str or "NOT_FOUND" in err_str:
                    break
                raise

    raise RuntimeError(f"Gemini API javob bermadi: {last_error}")


async def generate_invitation_html(
    invite_id: str,
    event_type: str,
    language: str,
    title_names: str,
    event_datetime: str,
    venue_name: str,
    map_url: Optional[str],
    design_style: str,
    extra_note: Optional[str],
    program_schedule: Optional[str] = None,
    music_style: str = "Romantik pianino",
    has_photo: bool = False,
) -> str:
    """
    Foydalanuvchi ma'lumotlari asosida Gemini API orqali premium HTML taklifnoma yaratadi.
    """
    style_guide = STYLE_DESCRIPTIONS.get(design_style, STYLE_DESCRIPTIONS["Atirgul muhabbati"])

    is_date_invite = "uchrashuv" in event_type.lower()
    special_date_instructions = ""
    if is_date_invite:
        special_date_instructions = """
SPECIAL ROMANTIC DATE INVITATION MODE (MUST STAND OUT FROM STANDARD INVITATIONS):
- This is a personal, intimate romantic date invitation — NOT a formal wedding or banquet!
- Opening Screen: Design a charming interactive love-letter / wax-sealed envelope reveal ("Sizga maxsus maktub bor 💌" / localized).
- Visuals: Include gentle floating CSS heart/sparkle particles in the background and warm glowing gradients.
- Vibe & Details Cards: Present the date mood/activity and dress-code/sweet promise from the host note in playful, stylish mini-cards.
- Interactive Playful RSVP: Make the RSVP feel like a fun, heartwarming question ("Uchrashuvga rozimisiz? 💖") with a glowing primary "Albatta boraman ❤️" button and a secondary "Bora olmayman 🙈" button (you may add a playful micro-interaction on the first click/hover of the decline button like a cute nudge message, while still allowing both choices to submit properly to `/api/rsvp/{invite_id}` with `guests_count: 1`).
"""

    photo_instruction = (
        f"HERO PHOTO: A custom photo WAS uploaded! Inside the Hero section, render an elegant arched/oval luxury frame containing `<img src=\"/invite/{invite_id}/photo\" alt=\"{title_names}\" style=\"width:100%;height:100%;object-fit:cover;\">`."
        if has_photo
        else "HERO PHOTO: No photo uploaded. Inside the Hero section, render a refined decorative SVG monogram/emblem crest instead of an `<img>`."
    )

    program_instruction = (
        f"Custom Event Program / Timeline items provided by host:\n{program_schedule}"
        if program_schedule
        else "Create a tasteful 3-4 item Event Program / Timeline appropriate for this event type and language."
    )

    music_map = {
        "Romantik pianino": "/webapp/audio/piano.mp3",
        "Klassik arfa": "/webapp/audio/harp.mp3",
        "Sevgi kuylari": "/webapp/audio/romantic.mp3",
        "Tungi serenada": "/webapp/audio/serenade.mp3",
        "Bahoriy vals": "/webapp/audio/waltz.mp3",
        "Sehrli nay va arfa": "/webapp/audio/magical.mp3",
        "Iliq akustik gitara": "/webapp/audio/acoustic.mp3",
        "Bayramona skripka": "/webapp/audio/violin.mp3",
    }
    music_src = music_map.get(music_style)
    music_instruction = (
        f'Background Music: Include `<audio id="bgMusic" loop preload="auto" src="{music_src}"></audio>` and play it on Opening Screen click + toggle with floating `🎵` button.'
        if music_src
        else "Background Music: No music (omit `<audio>` and music toggle button)."
    )

    user_prompt = f"""
Create a premium, bespoke digital invitation HTML page with the following exact details:

- INVITE_ID (use this exact ID in the RSVP fetch URL `/api/rsvp/{invite_id}`): {invite_id}
- Event Type: {event_type}
- Language for ALL UI text: {language}
- Main Names / Title: {title_names}
- Event Date & Time (ISO format for countdown & mini-calendar): {event_datetime}
- Venue Name: {venue_name}
- Map URL: {map_url if map_url else "Not provided (omit map button if empty)"}
- Design Style Preset: {design_style}
  Style Palette & Typography Guide: {style_guide}
- Additional Note / Wish from Host: {extra_note if extra_note else "Create a warm, tasteful invitation greeting appropriate for this event type and language."}
- {photo_instruction}
- {program_instruction}
- {music_instruction}
{special_date_instructions}
Important check:
- The RSVP form JavaScript MUST `fetch('/api/rsvp/{invite_id}', {{ method: 'POST', headers: {{ 'Content-Type': 'application/json' }}, body: JSON.stringify({{ guest_name, status, guests_count, message }}) }})`.
- Make sure `status` sends `"going"` when attending and `"not_going"` when not attending.
- Make sure the countdown parses `{event_datetime}` properly in JavaScript.
- Output ONLY the complete HTML document.
"""

    try:
        raw_html = await asyncio.to_thread(_call_gemini_sync, user_prompt)
        cleaned_html = clean_html_response(raw_html)

        if "<html" not in cleaned_html.lower() or "</html>" not in cleaned_html.lower():
            raise ValueError("AI qaytargan natija to'liq HTML hujjat emas.")

        # Xavfsizlik uchun: agar AI {INVITE_ID} placeholderini qoldirgan bo'lsa, almashtiramiz
        cleaned_html = cleaned_html.replace("{INVITE_ID}", invite_id)
        cleaned_html = cleaned_html.replace("__INVITE_ID__", invite_id)

        return cleaned_html
    except Exception as exc:
        logger.exception("Gemini orqali taklifnoma yaratishda xatolik: %s", exc)
        raise RuntimeError(f"Taklifnoma generatsiya qilishda xatolik yuz berdi: {exc}") from exc
