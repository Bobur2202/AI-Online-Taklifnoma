(() => {
  const tg = window.Telegram?.WebApp;

  if (tg) {
    tg.ready();
    tg.expand();
  }

  const telegramUserId = tg?.initDataUnsafe?.user?.id || 0;

  const I18N = {
    "O'zbek": {
      brandBadge: "💖 AI Taklifnoma Studio",
      brandTitle: "Yorqin Onlayn Taklifnoma",
      brandSub: "Har bir taklifnoma — yurakdan chiqqan unutilmas taassurot",
      step1Title: "Tadbir turi va tilni tanlang",
      step1Sub: "AI sizning tadbiringizga mos kayfiyat, rang va matn yaratadi.",
      eventTypeLabel: "Tadbir turi",
      wedding: "Nikoh to'yi",
      sunnat: "Sunnat to'yi",
      birthday: "Tug'ilgan kun",
      jubilee: "Yubiley",
      date: "Uchrashuvga taklif",
      specialPill: "❤️ Maxsus",
      dateSpecialSub: "Romantik konvert, yurakchalar va o'zgacha \"Ha / Yo'q\" o'yini",
      languageLabel: "Taklifnoma tili",
      nextBtn: "Davom etish →",
      backBtn: "← Orqaga",
      step2Title: "Tadbir tafsilotlari",
      step2Sub: "Taklifnomada ko'rinadigan asosiy ma'lumotlarni kiriting.",
      step2DateTitle: "Uchrashuv tafsilotlari 💌",
      step2DateSub: "Bu taklifnoma romantik konvert, yurakchalar va o'zgacha interaktiv o'yin bilan yaratiladi.",
      titleNamesLabel: "Asosiy qahramonlar ismi *",
      titleNamesPlaceholder: "Masalan: Azizbek & Madina",
      titleNamesDateLabel: "Kimdan kimga (yoki ismlar) *",
      titleNamesDatePlaceholder: "Masalan: Azizbekdan Madinaga",
      datetimeLabel: "Sana va vaqt *",
      venueNameLabel: "Manzil nomi *",
      venueNamePlaceholder: "Masalan: Versal To'yxonasi, Toshkent",
      venueNameDateLabel: "Uchrashuv joyi *",
      venueNameDatePlaceholder: "Masalan: Sunset Terrace Cafe, Tashkent City",
      mapUrlLabel: "Yandex / Google Maps havolasi (ixtiyoriy)",
      photoLabel: "Qahramonlar surati (ixtiyoriy)",
      uploadTitle: "Surat yuklash",
      uploadDone: "Surat yuklandi ✅",
      uploadSub: "Taklifnoma muqovasida chiroyli arka ichida ko'rinadi",
      clearPhoto: "O'chirish",
      programLabel: "Tadbir dasturi / Timeline (ixtiyoriy)",
      programPlaceholder: "18:00 - Mehmonlarni kutib olish\n19:00 - Asosiy dasturxon\n21:00 - Raqs va tabriklar",
      fillSample: "✨ Namuna qo'yish",
      dateMoodHeader: "💘 Uchrashuv muhiti (o'zgacha tajriba)",
      datePromisePlaceholder: "Shirin izoh yoki dress-kod (masalan: Tabassum bilan keling ✨)",
      moods: [
        "☕ Qahva va suhbat",
        "🍽 Kechki ovqat",
        "🎬 Kino va sayr",
        "🌹 Syurpriz uchrashuv",
      ],
      styles: {
        "Atirgul muhabbati": ["Atirgul muhabbati", "Yorqin pushti-qizil va iliq sevgi nuri"],
        "Shampan va Marjon": ["Shampan va Marjon", "Quyoshli marjon va shampan tillasi"],
        "Tungi romantika": ["Tungi romantika", "Olcha-bordo fon va yulduzli osmon"],
        "Bahoriy bog'": ["Bahoriy bog'", "Sakura pushtisi va lavanda nafisligi"],
        "Oltin klassika": ["Oltin klassika", "Shampan tillasi va fil suyagi"],
        "Zamonaviy milliy": ["Zamonaviy milliy", "Sharqona naqshlar va zumrad-tilla"],
        "Minimalist oq": ["Minimalist oq", "Sof oq fon va jurnal uslubi"],
        "Zumrad hashamat": ["Zumrad hashamat", "To'q zumrad va zarhal bezaklar"],
        "Tungi VIP": ["Tungi VIP", "Qora olmos va pushti-oltin"],
        "Teatr afishasi": ["Teatr afishasi", "4 pardali spektakl va qizil parda"],
        "Aviachipta": ["Aviachipta", "Boarding pass va viza muhri"],
        "Sehrli sandiq": ["Sehrli sandiq", "Oltin sandiq ochilishi va nur"],
      },
      tabCreate: "✨ Yaratish",
      tabMy: "📋 Taklifnomalarim",
      musicLabel: "Fon musiqasi",
      musicOpts: [
        "🎹 Romantik pianino",
        "🎻 Klassik arfa",
        "💖 Sevgi kuylari",
        "🌙 Tungi serenada",
        "🌸 Bahoriy vals",
        "✨ Sehrli nay va arfa",
        "☕ Iliq akustik gitara",
        "🥂 Bayramona skripka",
        "🔇 Musiqasiz",
      ],
      step3DateTitle: "💌 Uchrashuv uchun maxsus shablon",
      step3DateSub: "Faqat romantik uchrashuvlar uchun yaratilgan 6 ta o'zgacha shablon.",
      dateStyles: {
        "Sevgi maktubi": ["Sevgi maktubi", "Qizil mum muhr va atirgul barglari"],
        "Tungi yulduzlar": ["Tungi yulduzlar", "Yulduzli osmon va neon yurakchalar"],
        "Qahva va Quyosh": ["Qahva va Quyosh", "Iliq karamel, latte va quyosh nuri"],
        "Kino oqshomi": ["Kino oqshomi", "Retro chipta va oqshom seansi"],
        "Sakura bog'i": ["Sakura bog'i", "Uchayotgan yaproqlar va lavanda"],
        "Sirli syurpriz": ["Sirli syurpriz", "Oltin lenta va yurak urishi effekti"],
      },
      personalLinkLabel: "💌 Mehmon ismi bilan shaxsiy havola (ixtiyoriy)",
      guestPlaceholder: "Masalan: Madina",
      sharePersonalBtn: "📤 Yuborish",
      myInvitesTitle: "Mening taklifnomalarim",
      myInvitesSub: "Yaratilgan taklifnomalar, shaxsiy havolalar va mehmonlar javoblari.",
      noInvites: "Hali taklifnoma yaratilmagan. «✨ Yaratish» bo'limidan boshlang!",
      rsvpEmpty: "Hali mehmonlar javob bermagan.",
      step3Title: "Shablon va uslubni tanlang",
      step3Sub: "9 ta yorqin va premium shablondan birini tanlang.",
      extraNoteLabel: "Qo'shimcha tilak yoki izoh (ixtiyoriy)",
      extraNotePlaceholder: "Masalan: Sizning tashrifingiz biz uchun eng katta baxt!",
      generateBtn: "💖 Yaratish",
      loadingTitle: "AI taklifnoma yaratmoqda...",
      loadingHint: "Muhabbat ranglari, jonli animatsiyalar, teskari sanoq va RSVP formasi tayyorlanmoqda. Bu 10–20 soniya vaqt oladi.",
      resultTitle: "Taklifnomangiz tayyor!",
      resultSub: "Quyidagi havolani yuboring — javob kelganda darhol Telegramingizga xabar boradi.",
      previewBtn: "👁 Ko'rish",
      shareBtn: "📤 Telegramda ulashish",
      createAnotherBtn: "➕ Yana yaratish",
      errNames: "Iltimos, ismlarni kiriting.",
      errDatetime: "Iltimos, sana va vaqtni tanlang.",
      errVenue: "Iltimos, manzilni kiriting.",
      errServer: "Taklifnoma yaratishda xatolik yuz berdi.",
    },
    Rus: {
      brandBadge: "💖 AI Студия Приглашений",
      brandTitle: "Яркие Онлайн Приглашения",
      brandSub: "Каждое приглашение — искренние эмоции и стиль",
      step1Title: "Выберите событие и язык",
      step1Sub: "ИИ подберёт настроение, цвета и текст под ваше торжество.",
      eventTypeLabel: "Тип события",
      wedding: "Свадьба",
      sunnat: "Суннат-той",
      birthday: "День рождения",
      jubilee: "Юбилей",
      date: "Приглашение на свидание",
      specialPill: "❤️ Особое",
      dateSpecialSub: "Романтический конверт, сердечки и интерактив «Да / Нет»",
      languageLabel: "Язык приглашения",
      nextBtn: "Далее →",
      backBtn: "← Назад",
      step2Title: "Детали события",
      step2Sub: "Укажите основную информацию для вашего приглашения.",
      step2DateTitle: "Детали свидания 💌",
      step2DateSub: "Создадим романтический конверт с сердечками и интерактивом.",
      titleNamesLabel: "Имена главных героев *",
      titleNamesPlaceholder: "Например: Азизбек и Мадина",
      titleNamesDateLabel: "От кого и кому (или имена) *",
      titleNamesDatePlaceholder: "Например: От Азизбека для Мадины",
      datetimeLabel: "Дата и время *",
      venueNameLabel: "Название места *",
      venueNamePlaceholder: "Например: Банкетный зал Версаль, Ташкент",
      venueNameDateLabel: "Место встречи *",
      venueNameDatePlaceholder: "Например: Sunset Terrace Cafe, Tashkent City",
      mapUrlLabel: "Ссылка на Яндекс / Google Карты (необязательно)",
      photoLabel: "Фото героев (необязательно)",
      uploadTitle: "Загрузить фото",
      uploadDone: "Фото загружено ✅",
      uploadSub: "Будет красиво отображаться в арке на обложке",
      clearPhoto: "Удалить",
      programLabel: "Программа дня / Таймлайн (необязательно)",
      programPlaceholder: "18:00 - Сбор гостей\n19:00 - Праздничный ужин\n21:00 - Танцы и поздравления",
      fillSample: "✨ Вставить пример",
      dateMoodHeader: "💘 Атмосфера свидания (особый формат)",
      datePromisePlaceholder: "Милая заметка или дресс-код (напр.: Приходите с улыбкой ✨)",
      moods: [
        "☕ Кофе и беседа",
        "🍽 Романтический ужин",
        "🎬 Кино и прогулка",
        "🌹 Сюрприз-свидание",
      ],
      styles: {
        "Atirgul muhabbati": ["Любовь роз", "Яркий розово-алый свет и нежность"],
        "Shampan va Marjon": ["Шампань и коралл", "Солнечный коралл и золотой блеск"],
        "Tungi romantika": ["Ночная романтика", "Вишнёвый фон и звёздное небо"],
        "Bahoriy bog'": ["Весенний сад", "Сакура и нежная лаванда"],
        "Oltin klassika": ["Золотая классика", "Шампань золото и слоновая кость"],
        "Zamonaviy milliy": ["Современный национальный", "Восточные узоры и изумруд"],
        "Minimalist oq": ["Белый минимализм", "Чистый белый и журнальный стиль"],
        "Zumrad hashamat": ["Изумрудная роскошь", "Глубокий изумруд и золотой декор"],
        "Tungi VIP": ["Ночной VIP", "Чёрный бриллиант и розовое золото"],
        "Teatr afishasi": ["Театральная афиша", "Спектакль в 4 актах и занавес"],
        "Aviachipta": ["Авиабилет", "Посадочный талон и штамп визы"],
        "Sehrli sandiq": ["Волшебный сундук", "Открытие сундука с сиянием"],
      },
      tabCreate: "✨ Создать",
      tabMy: "📋 Мои приглашения",
      musicLabel: "Фоновая музыка",
      musicOpts: [
        "🎹 Романтическое пианино",
        "🎻 Классическая арфа",
        "💖 Мелодия любви",
        "🌙 Ночная серенада",
        "🌸 Весенний вальс",
        "✨ Волшебная флейта",
        "☕ Тёплая гитара",
        "🥂 Праздничная скрипка",
        "🔇 Без музыки",
      ],
      step3DateTitle: "💌 Особый шаблон для свидания",
      step3DateSub: "6 уникальных романтических шаблонов специально для встречи.",
      dateStyles: {
        "Sevgi maktubi": ["Любовное письмо", "Сургучная печать и лепестки роз"],
        "Tungi yulduzlar": ["Ночные звёзды", "Звёздное небо и неоновые сердца"],
        "Qahva va Quyosh": ["Кофе и Солнце", "Тёплая карамель и уют кафе"],
        "Kino oqshomi": ["Киновечер", "Ретро-билет и вечерний сеанс"],
        "Sakura bog'i": ["Сад сакуры", "Летящие лепестки и лаванда"],
        "Sirli syurpriz": ["Тайный сюрприз", "Золотая лента и биение сердца"],
      },
      personalLinkLabel: "💌 Персональная ссылка с именем гостя",
      guestPlaceholder: "Например: Мадина",
      sharePersonalBtn: "📤 Отправить",
      myInvitesTitle: "Мои приглашения",
      myInvitesSub: "Ваши приглашения, персональные ссылки и ответы гостей.",
      noInvites: "Пока нет приглашений. Создайте первое во вкладке «✨ Создать»!",
      rsvpEmpty: "Гости ещё не оставили ответов.",
      step3Title: "Выберите шаблон и стиль",
      step3Sub: "Выберите один из 9 ярких премиум-шаблонов.",
      extraNoteLabel: "Дополнительное пожелание (необязательно)",
      extraNotePlaceholder: "Например: Ваше присутствие — самое большое счастье для нас!",
      generateBtn: "💖 Создать",
      loadingTitle: "ИИ создаёт приглашение...",
      loadingHint: "Готовим дизайн, анимации, таймер обратного отсчёта и форму RSVP. Это займёт 10–20 секунд.",
      resultTitle: "Ваше приглашение готово!",
      resultSub: "Отправьте ссылку гостям — ответы сразу придут в ваш Telegram.",
      previewBtn: "👁 Посмотреть",
      shareBtn: "📤 Поделиться в Telegram",
      createAnotherBtn: "➕ Создать ещё",
      errNames: "Пожалуйста, введите имена.",
      errDatetime: "Пожалуйста, выберите дату и время.",
      errVenue: "Пожалуйста, укажите место проведения.",
      errServer: "Произошла ошибка при создании приглашения.",
    },
    Ingliz: {
      brandBadge: "💖 AI Invitation Studio",
      brandTitle: "Radiant Online Invitations",
      brandSub: "Every invitation crafted with warmth and elegance",
      step1Title: "Choose Event & Language",
      step1Sub: "AI will tailor the mood, colors, and wording for your occasion.",
      eventTypeLabel: "Event Type",
      wedding: "Wedding",
      sunnat: "Sunnat Celebration",
      birthday: "Birthday",
      jubilee: "Jubilee",
      date: "Romantic Date Invite",
      specialPill: "❤️ Special",
      dateSpecialSub: "Love letter reveal, floating hearts & playful Yes/No RSVP",
      languageLabel: "Invitation Language",
      nextBtn: "Continue →",
      backBtn: "← Back",
      step2Title: "Event Details",
      step2Sub: "Enter the main details to display on your invitation.",
      step2DateTitle: "Date Details 💌",
      step2DateSub: "Includes a romantic envelope reveal, hearts, and playful RSVP.",
      titleNamesLabel: "Main Names *",
      titleNamesPlaceholder: "e.g. Azizbek & Madina",
      titleNamesDateLabel: "From & To (or Names) *",
      titleNamesDatePlaceholder: "e.g. From Azizbek to Madina",
      datetimeLabel: "Date & Time *",
      venueNameLabel: "Venue Name *",
      venueNamePlaceholder: "e.g. Versailles Banquet Hall, Tashkent",
      venueNameDateLabel: "Meeting Place *",
      venueNameDatePlaceholder: "e.g. Sunset Terrace Cafe, Tashkent City",
      mapUrlLabel: "Yandex / Google Maps Link (optional)",
      photoLabel: "Hero Photo (optional)",
      uploadTitle: "Upload Photo",
      uploadDone: "Photo uploaded ✅",
      uploadSub: "Displayed inside an elegant arch frame on the cover",
      clearPhoto: "Remove",
      programLabel: "Event Program / Timeline (optional)",
      programPlaceholder: "18:00 - Guest arrival\n19:00 - Dinner & toasts\n21:00 - Music & dancing",
      fillSample: "✨ Insert sample",
      dateMoodHeader: "💘 Date Atmosphere (special experience)",
      datePromisePlaceholder: "Sweet note or dress code (e.g. Come with a smile ✨)",
      moods: [
        "☕ Coffee & chat",
        "🍽 Romantic dinner",
        "🎬 Cinema & walk",
        "🌹 Surprise date",
      ],
      styles: {
        "Atirgul muhabbati": ["Rose Romance", "Vibrant rose-pink & warm glow"],
        "Shampan va Marjon": ["Champagne & Coral", "Sunlit coral & warm gold"],
        "Tungi romantika": ["Midnight Romance", "Deep cherry & starry sky"],
        "Bahoriy bog'": ["Spring Garden", "Cherry blossom & soft lavender"],
        "Oltin klassika": ["Golden Classic", "Champagne gold & warm ivory"],
        "Zamonaviy milliy": ["Modern National", "Eastern ornaments & emerald gold"],
        "Minimalist oq": ["Minimalist White", "Pure white & editorial style"],
        "Zumrad hashamat": ["Emerald Luxury", "Deep emerald & gold leaf accents"],
        "Tungi VIP": ["Night VIP", "Obsidian black & rose gold"],
        "Teatr afishasi": ["Theater Playbill", "4-act premiere & velvet curtains"],
        "Aviachipta": ["Boarding Pass", "Flight ticket & passport stamp"],
        "Sehrli sandiq": ["Magic Chest", "Enchanted treasure box reveal"],
      },
      tabCreate: "✨ Create",
      tabMy: "📋 My Invitations",
      musicLabel: "Background Music",
      musicOpts: [
        "🎹 Romantic Piano",
        "🎻 Classic Harp",
        "💖 Love Melodies",
        "🌙 Night Serenade",
        "🌸 Spring Waltz",
        "✨ Magic Flute & Harp",
        "☕ Warm Acoustic Guitar",
        "🥂 Festive Violin",
        "🔇 No Music",
      ],
      step3DateTitle: "💌 Special Date Template",
      step3DateSub: "6 exclusive romantic templates crafted just for your date.",
      dateStyles: {
        "Sevgi maktubi": ["Love Letter", "Wax seal & floating rose petals"],
        "Tungi yulduzlar": ["Starry Night", "Starlight sky & neon hearts"],
        "Qahva va Quyosh": ["Coffee & Sunshine", "Warm caramel, latte & cozy vibe"],
        "Kino oqshomi": ["Movie Night", "Retro cinema ticket & evening show"],
        "Sakura bog'i": ["Sakura Garden", "Floating blossoms & soft lavender"],
        "Sirli syurpriz": ["Secret Surprise", "Golden ribbon & heartbeat reveal"],
      },
      personalLinkLabel: "💌 Personal Link with Guest Name (optional)",
      guestPlaceholder: "e.g. Madina",
      sharePersonalBtn: "📤 Send",
      myInvitesTitle: "My Invitations",
      myInvitesSub: "Your created invitations, personal guest links, and RSVPs.",
      noInvites: "No invitations yet. Create your first one in the Create tab!",
      rsvpEmpty: "No guest replies yet.",
      step3Title: "Choose Template & Style",
      step3Sub: "Pick one of 9 vibrant premium templates.",
      extraNoteLabel: "Additional Wish or Note (optional)",
      extraNotePlaceholder: "e.g. Your presence means the world to us!",
      generateBtn: "💖 Create",
      loadingTitle: "AI is crafting your invitation...",
      loadingHint: "Preparing colors, animations, countdown timer, and RSVP form. Takes 10–20 seconds.",
      resultTitle: "Your Invitation is Ready!",
      resultSub: "Share this link — replies will arrive straight to your Telegram.",
      previewBtn: "👁 Preview",
      shareBtn: "📤 Share on Telegram",
      createAnotherBtn: "➕ Create Another",
      errNames: "Please enter the names.",
      errDatetime: "Please select date and time.",
      errVenue: "Please enter the venue name.",
      errServer: "Failed to create invitation.",
    },
  };

  const state = {
    step: 1,
    event_type: "Nikoh to'yi",
    language: "O'zbek",
    design_style: "Atirgul muhabbati",
    date_design_style: "Sevgi maktubi",
    date_mood: "Qahva va samimiy suhbat",
    photo_data: null,
    generatedUrl: "",
  };

  const formScreen = document.getElementById("formScreen");
  const loadingScreen = document.getElementById("loadingScreen");
  const resultScreen = document.getElementById("resultScreen");
  const stepperDots = document.querySelectorAll(".step-dot");
  const stepPanels = document.querySelectorAll(".step-panel");
  const errorBanner = document.getElementById("errorBanner");

  const step2Title = document.getElementById("step2Title");
  const step2Sub = document.getElementById("step2Sub");
  const titleNamesLabel = document.getElementById("titleNamesLabel");
  const titleNamesInput = document.getElementById("titleNames");
  const venueNameLabel = document.getElementById("venueNameLabel");
  const venueNameInput = document.getElementById("venueName");
  const dateExtrasBox = document.getElementById("dateExtrasBox");
  const datePromiseInput = document.getElementById("datePromise");

  const eventDatetimeInput = document.getElementById("eventDatetime");
  const mapUrlInput = document.getElementById("mapUrl");
  const extraNoteInput = document.getElementById("extraNote");
  const programScheduleInput = document.getElementById("programSchedule");
  const fillSampleProgramBtn = document.getElementById("fillSampleProgramBtn");
  const photoInput = document.getElementById("photoInput");
  const uploadThumb = document.getElementById("uploadThumb");
  const uploadTitle = document.getElementById("uploadTitle");
  const clearPhotoBtn = document.getElementById("clearPhotoBtn");

  const resultUrlInput = document.getElementById("resultUrlInput");
  const copyLinkBtn = document.getElementById("copyLinkBtn");
  const previewBtn = document.getElementById("previewBtn");
  const shareBtn = document.getElementById("shareBtn");
  const createAnotherBtn = document.getElementById("createAnotherBtn");

  const musicStyleSelect = document.getElementById("musicStyle");
  const musicPreviewBtn = document.getElementById("musicPreviewBtn");
  const guestNameInput = document.getElementById("guestNameInput");
  const sharePersonalBtn = document.getElementById("sharePersonalBtn");
  const tabCreateBtn = document.getElementById("tabCreateBtn");
  const tabMyBtn = document.getElementById("tabMyBtn");
  const stepperEl = document.getElementById("stepper");
  const myInvitesScreen = document.getElementById("myInvitesScreen");
  const myInvitesList = document.getElementById("myInvitesList");

  // Default sana: bugundan 7 kun keyin soat 19:00
  const defaultDate = new Date(Date.now() + 7 * 24 * 60 * 60 * 1000);
  defaultDate.setHours(19, 0, 0, 0);
  const localIso = new Date(defaultDate.getTime() - defaultDate.getTimezoneOffset() * 60000)
    .toISOString()
    .slice(0, 16);
  eventDatetimeInput.value = localIso;

  function t() {
    return I18N[state.language] || I18N["O'zbek"];
  }

  function applyLanguage() {
    const dict = t();
    document.getElementById("brandBadge").textContent = dict.brandBadge;
    document.getElementById("brandTitle").textContent = dict.brandTitle;
    document.getElementById("brandSub").textContent = dict.brandSub;

    document.getElementById("step1Title").textContent = dict.step1Title;
    document.getElementById("step1Sub").textContent = dict.step1Sub;
    document.getElementById("eventTypeLabel").textContent = dict.eventTypeLabel;
    document.getElementById("languageLabel").textContent = dict.languageLabel;
    document.getElementById("specialPill").textContent = dict.specialPill;
    document.getElementById("dateSpecialSub").textContent = dict.dateSpecialSub;

    document.querySelectorAll("#eventTypeGrid [data-key]").forEach((el) => {
      const key = el.dataset.key;
      if (dict[key]) el.textContent = dict[key];
    });

    document.getElementById("toStep2Btn").textContent = dict.nextBtn;
    document.getElementById("toStep3Btn").textContent = dict.nextBtn;
    document.getElementById("backToStep1Btn").textContent = dict.backBtn;
    document.getElementById("backToStep2Btn").textContent = dict.backBtn;

    document.getElementById("datetimeLabel").textContent = dict.datetimeLabel;
    document.getElementById("mapUrlLabel").textContent = dict.mapUrlLabel;
    document.getElementById("photoLabel").textContent = dict.photoLabel;
    uploadTitle.textContent = state.photo_data ? dict.uploadDone : dict.uploadTitle;
    document.getElementById("uploadSub").textContent = dict.uploadSub;
    clearPhotoBtn.textContent = dict.clearPhoto;
    document.getElementById("programLabel").textContent = dict.programLabel;
    programScheduleInput.placeholder = dict.programPlaceholder;
    fillSampleProgramBtn.textContent = dict.fillSample;

    const dateHeaderEl = document.querySelector(".date-extras-header");
    if (dateHeaderEl) dateHeaderEl.textContent = dict.dateMoodHeader;
    datePromiseInput.placeholder = dict.datePromisePlaceholder;
    document.querySelectorAll("#dateMoodGrid .mood-btn").forEach((btn, idx) => {
      if (dict.moods[idx]) btn.textContent = dict.moods[idx];
    });

    document.querySelectorAll("#designStyleList .style-card").forEach((card) => {
      const styleKey = card.dataset.value;
      const tr = dict.styles[styleKey];
      if (tr) {
        const strong = card.querySelector(".style-info strong");
        const span = card.querySelector(".style-info span");
        if (strong) strong.textContent = tr[0];
        if (span) span.textContent = tr[1];
      }
    });

    document.querySelectorAll("#dateStyleList .style-card").forEach((card) => {
      const styleKey = card.dataset.value;
      const tr = dict.dateStyles?.[styleKey];
      if (tr) {
        const strong = card.querySelector(".style-info strong");
        const span = card.querySelector(".style-info span");
        if (strong) strong.textContent = tr[0];
        if (span) span.textContent = tr[1];
      }
    });

    document.getElementById("step3Title").textContent = dict.step3Title;
    document.getElementById("step3Sub").textContent = dict.step3Sub;
    document.getElementById("extraNoteLabel").textContent = dict.extraNoteLabel;
    extraNoteInput.placeholder = dict.extraNotePlaceholder;
    document.getElementById("generateBtn").textContent = dict.generateBtn;

    document.getElementById("loadingTitle").textContent = dict.loadingTitle;
    document.getElementById("loadingHint").textContent = dict.loadingHint;
    document.getElementById("resultTitle").textContent = dict.resultTitle;
    document.getElementById("resultSub").textContent = dict.resultSub;
    previewBtn.textContent = dict.previewBtn;
    shareBtn.textContent = dict.shareBtn;
    createAnotherBtn.textContent = dict.createAnotherBtn;

    tabCreateBtn.textContent = dict.tabCreate;
    tabMyBtn.textContent = dict.tabMy;
    document.getElementById("musicLabel").textContent = dict.musicLabel;
    Array.from(musicStyleSelect.options).forEach((opt, i) => {
      if (dict.musicOpts[i]) opt.textContent = dict.musicOpts[i];
    });
    document.getElementById("personalLinkLabel").textContent = dict.personalLinkLabel;
    guestNameInput.placeholder = dict.guestPlaceholder;
    sharePersonalBtn.textContent = dict.sharePersonalBtn;
    document.getElementById("myInvitesTitle").textContent = dict.myInvitesTitle;
    document.getElementById("myInvitesSub").textContent = dict.myInvitesSub;

    updateStep2ForEventType();
  }

  function updateStep2ForEventType() {
    const dict = t();
    const isDateInvite = state.event_type === "Uchrashuvga taklif";

    dateExtrasBox.classList.toggle("hidden", !isDateInvite);

    if (isDateInvite) {
      step2Title.textContent = dict.step2DateTitle;
      step2Sub.textContent = dict.step2DateSub;
      titleNamesLabel.textContent = dict.titleNamesDateLabel;
      titleNamesInput.placeholder = dict.titleNamesDatePlaceholder;
      venueNameLabel.textContent = dict.venueNameDateLabel;
      venueNameInput.placeholder = dict.venueNameDatePlaceholder;
    } else {
      step2Title.textContent = dict.step2Title;
      step2Sub.textContent = dict.step2Sub;
      titleNamesLabel.textContent = dict.titleNamesLabel;
      titleNamesInput.placeholder = dict.titleNamesPlaceholder;
      venueNameLabel.textContent = dict.venueNameLabel;
      venueNameInput.placeholder = dict.venueNamePlaceholder;
    }
  }

  function updateStep3ForEventType() {
    const dict = t();
    const isDateInvite = state.event_type === "Uchrashuvga taklif";
    const regularList = document.getElementById("designStyleList");
    const dateList = document.getElementById("dateStyleList");

    if (regularList && dateList) {
      regularList.classList.toggle("hidden", isDateInvite);
      dateList.classList.toggle("hidden", !isDateInvite);
    }

    document.getElementById("step3Title").textContent = isDateInvite
      ? dict.step3DateTitle
      : dict.step3Title;
    document.getElementById("step3Sub").textContent = isDateInvite
      ? dict.step3DateSub
      : dict.step3Sub;
  }

  function showStep(stepNum) {
    state.step = stepNum;
    if (stepNum === 2) {
      updateStep2ForEventType();
    } else if (stepNum === 3) {
      updateStep3ForEventType();
    }

    stepPanels.forEach((panel) => {
      panel.classList.toggle("active", Number(panel.dataset.step) === stepNum);
    });

    stepperDots.forEach((dot) => {
      const dotStep = Number(dot.dataset.step);
      dot.classList.toggle("active", dotStep === stepNum);
      dot.classList.toggle("done", dotStep < stepNum);
    });

    hideError();
    window.scrollTo({ top: 0, behavior: "smooth" });
  }

  function showError(msg) {
    errorBanner.textContent = msg;
    errorBanner.classList.remove("hidden");
  }

  function hideError() {
    errorBanner.textContent = "";
    errorBanner.classList.add("hidden");
  }

  function notifyUser(message) {
    if (tg?.showAlert) {
      tg.showAlert(message);
    } else {
      alert(message);
    }
  }

  function bindSelectionGroup(containerId, selector, stateKey, onChange) {
    const container = document.getElementById(containerId);
    if (!container) return;

    container.addEventListener("click", (e) => {
      const target = e.target.closest(selector);
      if (!target) return;

      container.querySelectorAll(selector).forEach((el) => el.classList.remove("selected"));
      target.classList.add("selected");
      state[stateKey] = target.dataset.value;

      if (onChange) onChange(state[stateKey]);

      if (tg?.HapticFeedback) {
        tg.HapticFeedback.selectionChanged();
      }
    });
  }

  bindSelectionGroup("eventTypeGrid", ".choice-card", "event_type");
  bindSelectionGroup("languageGroup", ".pill-btn", "language", () => applyLanguage());
  bindSelectionGroup("designStyleList", ".style-card", "design_style");
  bindSelectionGroup("dateStyleList", ".style-card", "date_design_style");
  bindSelectionGroup("dateMoodGrid", ".mood-btn", "date_mood");

  document.getElementById("toStep2Btn").addEventListener("click", () => showStep(2));
  document.getElementById("backToStep1Btn").addEventListener("click", () => showStep(1));

  document.getElementById("toStep3Btn").addEventListener("click", () => {
    const dict = t();
    if (!titleNamesInput.value.trim()) {
      notifyUser(dict.errNames);
      titleNamesInput.focus();
      return;
    }
    if (!eventDatetimeInput.value) {
      notifyUser(dict.errDatetime);
      eventDatetimeInput.focus();
      return;
    }
    if (!venueNameInput.value.trim()) {
      notifyUser(dict.errVenue);
      venueNameInput.focus();
      return;
    }
    showStep(3);
  });

  document.getElementById("backToStep2Btn").addEventListener("click", () => showStep(2));

  photoInput.addEventListener("change", (e) => {
    const file = e.target.files?.[0];
    if (!file) return;

    const reader = new FileReader();
    reader.onload = (ev) => {
      const img = new Image();
      img.onload = () => {
        const maxSide = 800;
        let { width, height } = img;
        if (width > maxSide || height > maxSide) {
          if (width > height) {
            height = Math.round((height * maxSide) / width);
            width = maxSide;
          } else {
            width = Math.round((width * maxSide) / height);
            height = maxSide;
          }
        }
        const canvas = document.createElement("canvas");
        canvas.width = width;
        canvas.height = height;
        const ctx = canvas.getContext("2d");
        ctx.drawImage(img, 0, 0, width, height);

        const dataUrl = canvas.toDataURL("image/jpeg", 0.82);
        state.photo_data = dataUrl;
        uploadThumb.innerHTML = `<img src="${dataUrl}" alt="Preview" />`;
        uploadTitle.textContent = t().uploadDone;
        clearPhotoBtn.classList.remove("hidden");
      };
      img.src = ev.target.result;
    };
    reader.readAsDataURL(file);
  });

  clearPhotoBtn.addEventListener("click", (e) => {
    e.preventDefault();
    e.stopPropagation();
    state.photo_data = null;
    photoInput.value = "";
    uploadThumb.innerHTML = "🖼️";
    uploadTitle.textContent = t().uploadTitle;
    clearPhotoBtn.classList.add("hidden");
  });

  fillSampleProgramBtn.addEventListener("click", () => {
    if (state.event_type === "Uchrashuvga taklif") {
      programScheduleInput.value =
        "18:30 - Uchrashuv va birinchi tabassum\n19:00 - Issiq qahva va samimiy suhbat\n20:30 - Tungi shahar bo'ylab sayr";
    } else if (state.event_type === "Tug'ilgan kun" || state.event_type === "Yubiley") {
      programScheduleInput.value =
        "18:00 - Mehmonlarni kutib olish\n19:00 - Bayram dasturxoni va tabriklar\n20:30 - Tort kesish va raqslar";
    } else {
      programScheduleInput.value =
        "17:30 - Mehmonlarni kutib olish\n18:00 - Kelin-kuyovning kirib kelishi\n19:00 - Bayram dasturxoni\n21:00 - Raqs va tabriklar";
    }
  });

  document.getElementById("inviteForm").addEventListener("submit", async (e) => {
    e.preventDefault();
    hideError();

    let combinedNote = extraNoteInput.value.trim();
    if (state.event_type === "Uchrashuvga taklif") {
      const dateDetails = [`Uchrashuv kayfiyati: ${state.date_mood}`];
      if (datePromiseInput.value.trim()) {
        dateDetails.push(`Maxsus izoh/dress-kod: ${datePromiseInput.value.trim()}`);
      }
      if (combinedNote) {
        dateDetails.push(`Shaxsiy tilak: ${combinedNote}`);
      }
      combinedNote = dateDetails.join(" | ");
    }

    const payload = {
      telegram_id: telegramUserId,
      event_type: state.event_type,
      language: state.language,
      title_names: titleNamesInput.value.trim(),
      event_datetime: eventDatetimeInput.value,
      venue_name: venueNameInput.value.trim(),
      map_url: mapUrlInput.value.trim() || null,
      design_style:
        state.event_type === "Uchrashuvga taklif"
          ? state.date_design_style
          : state.design_style,
      extra_note: combinedNote || null,
      program_schedule: programScheduleInput.value.trim() || null,
      music_style: musicStyleSelect.value,
      photo_data: state.photo_data || null,
    };

    formScreen.classList.add("hidden");
    loadingScreen.classList.remove("hidden");

    try {
      const response = await fetch("/api/generate", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify(payload),
      });

      const data = await response.json().catch(() => ({}));

      if (!response.ok) {
        throw new Error(data.detail || t().errServer);
      }

      state.generatedUrl = data.url;
      resultUrlInput.value = data.url;

      loadingScreen.classList.add("hidden");
      resultScreen.classList.remove("hidden");

      if (tg?.HapticFeedback) {
        tg.HapticFeedback.notificationOccurred("success");
      }
    } catch (err) {
      loadingScreen.classList.add("hidden");
      formScreen.classList.remove("hidden");
      showError(err.message || t().errServer);

      if (tg?.HapticFeedback) {
        tg.HapticFeedback.notificationOccurred("error");
      }
    }
  });

  copyLinkBtn.addEventListener("click", async () => {
    if (!state.generatedUrl) return;
    try {
      await navigator.clipboard.writeText(state.generatedUrl);
      copyLinkBtn.textContent = "✅";
      setTimeout(() => {
        copyLinkBtn.textContent = "📋";
      }, 1600);
    } catch {
      resultUrlInput.select();
      document.execCommand("copy");
    }
  });

  previewBtn.addEventListener("click", () => {
    if (!state.generatedUrl) return;
    if (tg?.openLink) {
      tg.openLink(state.generatedUrl);
    } else {
      window.open(state.generatedUrl, "_blank", "noopener,noreferrer");
    }
  });

  shareBtn.addEventListener("click", () => {
    if (!state.generatedUrl) return;
    const shareText =
      state.event_type === "Uchrashuvga taklif"
        ? `💌 ${titleNamesInput.value.trim()} — ${state.language === "Rus" ? "приглашение на свидание!" : state.language === "Ingliz" ? "romantic date invitation!" : "sizga maxsus uchrashuv taklifnomasi!"}`
        : `✨ ${titleNamesInput.value.trim()} — ${state.event_type}`;
    const shareUrl = `https://t.me/share/url?url=${encodeURIComponent(state.generatedUrl)}&text=${encodeURIComponent(shareText)}`;
    if (tg?.openTelegramLink) {
      tg.openTelegramLink(shareUrl);
    } else {
      window.open(shareUrl, "_blank", "noopener,noreferrer");
    }
  });

  createAnotherBtn.addEventListener("click", () => {
    resultScreen.classList.add("hidden");
    formScreen.classList.remove("hidden");
    showStep(1);
  });

  // Shaxsiy mehmon havolasi bilan ulashish (?guest=...)
  sharePersonalBtn.addEventListener("click", () => {
    if (!state.generatedUrl) return;
    const gName = guestNameInput.value.trim();
    const personalUrl = gName
      ? `${state.generatedUrl}?guest=${encodeURIComponent(gName)}`
      : state.generatedUrl;
    const shareText = gName
      ? `💌 ${gName}, ${titleNamesInput.value.trim()} — ${state.event_type}!`
      : `✨ ${titleNamesInput.value.trim()} — ${state.event_type}`;
    const shareUrl = `https://t.me/share/url?url=${encodeURIComponent(personalUrl)}&text=${encodeURIComponent(shareText)}`;
    if (tg?.openTelegramLink) {
      tg.openTelegramLink(shareUrl);
    } else {
      window.open(shareUrl, "_blank", "noopener,noreferrer");
    }
  });

  // Fon musiqasini oldindan eshitib ko'rish (Haqiqiy MP3)
  const MUSIC_FILES = {
    "Romantik pianino": "/webapp/audio/piano.mp3",
    "Klassik arfa": "/webapp/audio/harp.mp3",
    "Sevgi kuylari": "/webapp/audio/romantic.mp3",
    "Tungi serenada": "/webapp/audio/serenade.mp3",
    "Bahoriy vals": "/webapp/audio/waltz.mp3",
    "Sehrli nay va arfa": "/webapp/audio/magical.mp3",
    "Iliq akustik gitara": "/webapp/audio/acoustic.mp3",
    "Bayramona skripka": "/webapp/audio/violin.mp3",
  };
  let previewAudio = null;

  function stopMusicPreview() {
    if (previewAudio) {
      previewAudio.pause();
      previewAudio.currentTime = 0;
      previewAudio = null;
    }
    musicPreviewBtn.classList.remove("playing");
    musicPreviewBtn.textContent = "▶";
  }

  musicPreviewBtn.addEventListener("click", () => {
    if (previewAudio || musicStyleSelect.value === "Musiqasiz") {
      stopMusicPreview();
      return;
    }

    const src = MUSIC_FILES[musicStyleSelect.value] || MUSIC_FILES["Romantik pianino"];
    previewAudio = new Audio(src);
    previewAudio.volume = 0.7;
    previewAudio.play().catch(() => {});
    previewAudio.addEventListener("ended", stopMusicPreview);
    musicPreviewBtn.classList.add("playing");
    musicPreviewBtn.textContent = "⏹";
  });

  musicStyleSelect.addEventListener("change", () => {
    if (previewAudio) stopMusicPreview();
  });

  // Tablar ("Yaratish" | "Taklifnomalarim")
  function switchTab(tabName) {
    tabCreateBtn.classList.toggle("active", tabName === "create");
    tabMyBtn.classList.toggle("active", tabName === "my");

    if (tabName === "my") {
      formScreen.classList.add("hidden");
      loadingScreen.classList.add("hidden");
      resultScreen.classList.add("hidden");
      stepperEl.classList.add("hidden");
      myInvitesScreen.classList.remove("hidden");
      loadMyInvitations();
    } else {
      myInvitesScreen.classList.add("hidden");
      stepperEl.classList.remove("hidden");
      formScreen.classList.remove("hidden");
      showStep(state.step);
    }
  }

  tabCreateBtn.addEventListener("click", () => switchTab("create"));
  tabMyBtn.addEventListener("click", () => switchTab("my"));

  function escapeHtml(str) {
    return String(str || "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  async function loadMyInvitations() {
    myInvitesList.innerHTML = `<div class="empty-state">⏳ ...</div>`;
    try {
      const res = await fetch(`/api/my-invitations/${telegramUserId}`);
      const data = await res.json();
      const items = data.invitations || [];

      if (!items.length) {
        myInvitesList.innerHTML = `<div class="empty-state">${escapeHtml(t().noInvites)}</div>`;
        return;
      }

      myInvitesList.innerHTML = "";
      items.forEach((inv) => {
        const card = document.createElement("div");
        card.className = "invite-item";
        card.innerHTML = `
          <div class="invite-item-head">
            <div class="invite-item-title">${escapeHtml(inv.title_names)}</div>
            <span class="invite-stat-pill">👥 ${inv.going_guests} (${inv.rsvp_total})</span>
          </div>
          <div class="invite-item-meta">${escapeHtml(inv.event_type)} • ${escapeHtml(inv.event_datetime.replace("T", " "))}<br/>📍 ${escapeHtml(inv.venue_name)}</div>
          <div class="invite-item-actions">
            <button type="button" class="sm-btn primary" data-act="view">👁</button>
            <button type="button" class="sm-btn" data-act="share">📤</button>
            <button type="button" class="sm-btn" data-act="rsvps">💬 (${inv.rsvp_total})</button>
            <button type="button" class="sm-btn danger" data-act="del">🗑</button>
          </div>
          <div class="rsvp-drawer hidden"></div>
        `;

        card.querySelector('[data-act="view"]').addEventListener("click", () => {
          if (tg?.openLink) tg.openLink(inv.url);
          else window.open(inv.url, "_blank", "noopener,noreferrer");
        });

        card.querySelector('[data-act="share"]').addEventListener("click", () => {
          const shareUrl = `https://t.me/share/url?url=${encodeURIComponent(inv.url)}&text=${encodeURIComponent(inv.title_names)}`;
          if (tg?.openTelegramLink) tg.openTelegramLink(shareUrl);
          else window.open(shareUrl, "_blank", "noopener,noreferrer");
        });

        const drawer = card.querySelector(".rsvp-drawer");
        card.querySelector('[data-act="rsvps"]').addEventListener("click", () => {
          drawer.classList.toggle("hidden");
          if (!drawer.dataset.loaded) {
            drawer.dataset.loaded = "1";
            if (!inv.rsvps.length) {
              drawer.innerHTML = `<div class="rsvp-row">${escapeHtml(t().rsvpEmpty)}</div>`;
            } else {
              drawer.innerHTML = inv.rsvps
                .map((r) => {
                  const icon = ["going", "boraman", "yes", "attending"].includes(String(r.status).toLowerCase()) ? "✅" : "❌";
                  const msg = r.message ? `<br/><i>${escapeHtml(r.message)}</i>` : "";
                  return `<div class="rsvp-row">${icon} <b>${escapeHtml(r.guest_name)}</b> (${r.guests_count})${msg}</div>`;
                })
                .join("");
            }
          }
        });

        card.querySelector('[data-act="del"]').addEventListener("click", async () => {
          try {
            const delRes = await fetch(`/api/invitations/${inv.id}?telegram_id=${telegramUserId}`, {
              method: "DELETE",
            });
            if (delRes.ok) card.remove();
          } catch {}
        });

        myInvitesList.appendChild(card);
      });
    } catch {
      myInvitesList.innerHTML = `<div class="empty-state">${escapeHtml(t().errServer)}</div>`;
    }
  }

  applyLanguage();
})();
