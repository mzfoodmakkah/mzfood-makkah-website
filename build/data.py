# -*- coding: utf-8 -*-
"""
MZ FOOD — single source of truth for site content (RU authoritative, EN/AR translated).
Only real, verified facts. Anything not confirmed is marked NEEDS_CONFIRMATION and
rendered as an honest "ask on WhatsApp" placeholder instead of invented data.
"""

BASE_URL = "https://mzfoodmakkah.com"
BASE_PATH = ""  # served from custom domain root (mzfoodmakkah.com), no path prefix

LANGS = ["ru", "en", "ar"]
DEFAULT_LANG = "ru"

LANG_META = {
    "ru": {"dir": "ltr", "html_lang": "ru", "label": "Русский", "short": "RU"},
    "en": {"dir": "ltr", "html_lang": "en", "label": "English", "short": "EN"},
    "ar": {"dir": "rtl", "html_lang": "ar", "label": "العربية", "short": "AR"},
}

# RU keeps its existing, already-indexed slugs. EN/AR use latin slugs for consistency.
SLUGS = {
    "home":        {"ru": "",            "en": "",             "ar": ""},
    "menu":        {"ru": "menu",        "en": "menu",         "ar": "menu"},
    "about":       {"ru": "o-nas",       "en": "about",        "ar": "about"},
    "delivery":    {"ru": "dostavka",    "en": "delivery",     "ar": "delivery"},
    "reviews":     {"ru": "otzyvy",      "en": "reviews",      "ar": "reviews"},
    "contacts":    {"ru": "kontakty",    "en": "contacts",     "ar": "contacts"},
    # Non-branded SEO landing pages (added 15 Sep 2026) — for searchers who don't
    # know the MZ FOOD name yet and search by cuisine/dish instead. Not in main nav,
    # but included in sitemap/hreflang and cross-linked from Menu.
    "uzbek_cuisine": {"ru": "uzbekskaya-kuhnya-v-mekke", "en": "uzbek-food-makkah", "ar": "uzbek-food-makkah"},
    "plov":          {"ru": "plov-v-mekke",              "en": "plov-in-makkah",   "ar": "plov-in-makkah"},
    "russian_cuisine": {"ru": "russkaya-kuhnya-v-mekke",     "en": "russian-food-makkah", "ar": "russian-food-makkah"},
    "chechen_cuisine": {"ru": "chechenskaya-kuhnya-v-mekke", "en": "chechen-food-makkah", "ar": "chechen-food-makkah"},
    "lagman":          {"ru": "lagman-v-mekke",              "en": "lagman-makkah",       "ar": "lagman-makkah"},
    "hotel_delivery":  {"ru": "dostavka-edy-v-otel-mekka",   "en": "hotel-food-delivery-makkah", "ar": "hotel-food-delivery-makkah"},
}

PAGE_ORDER = ["home", "menu", "about", "delivery", "reviews", "contacts"]

CONTACT = {
    "phone_display": "+966 55 083 9208",
    "phone_tel": "+966550839208",
    "whatsapp_number": "966550839208",
    "email": "mzfoodksa@gmail.com",
    "instagram_url": "https://instagram.com/mzfoodksa",
    "instagram_handle": "@mzfoodksa",
    "maps_url": "https://www.google.com/maps/search/?api=1&query=MZ+Food+Makkah+Omran+Ibn+Hisn+St+Al+Zahir",
    # Address kept in Latin script consistently across all languages — this is the
    # verified real address as used on the live site and Google Business Profile.
    "address_line": "Omran Ibn Hisn St, Al Zahir, Makkah 24225",
    "address_country": {"ru": "Саудовская Аравия", "en": "Saudi Arabia", "ar": "المملكة العربية السعودية"},
}

NAV = {
    "home":     {"ru": "Главная",  "en": "Home",     "ar": "الرئيسية"},
    "menu":     {"ru": "Меню",     "en": "Menu",     "ar": "المنيو"},
    "about":    {"ru": "О нас",    "en": "About",    "ar": "من نحن"},
    "delivery": {"ru": "Доставка", "en": "Delivery", "ar": "التوصيل"},
    "reviews":  {"ru": "Отзывы",   "en": "Reviews",  "ar": "التقييمات"},
    "contacts": {"ru": "Контакты", "en": "Contacts", "ar": "تواصل"},
    # Breadcrumb labels only — these two are not in PAGE_ORDER, so they don't appear in the main nav.
    "uzbek_cuisine": {"ru": "Узбекская кухня", "en": "Uzbek Cuisine", "ar": "المطبخ الأوزبكي"},
    "plov": {"ru": "Плов", "en": "Plov", "ar": "البلوف"},
    "russian_cuisine": {"ru": "Русская кухня", "en": "Russian Cuisine", "ar": "المطبخ الروسي"},
    "chechen_cuisine": {"ru": "Чеченская и кавказская кухня", "en": "Chechen & Caucasian Cuisine", "ar": "المطبخ الشيشاني والقوقازي"},
    "lagman": {"ru": "Лагман", "en": "Lagman", "ar": "لغمان"},
    "hotel_delivery": {"ru": "Доставка в отели и группам", "en": "Hotel & Group Delivery", "ar": "توصيل للفنادق والمجموعات"},
}

CTA = {
    "order_whatsapp": {"ru": "Заказать в WhatsApp", "en": "Order on WhatsApp", "ar": "اطلب عبر واتساب"},
    "view_menu":       {"ru": "Смотреть меню",       "en": "View Menu",        "ar": "عرض المنيو"},
    "view_full_menu":  {"ru": "Всё меню и цены",     "en": "Full Menu & Prices","ar": "كل المنيو والأسعار"},
    "call":            {"ru": "Позвонить",           "en": "Call",             "ar": "اتصل بنا"},
    "read_more":       {"ru": "Подробнее",           "en": "Read more",        "ar": "المزيد"},
    "open_maps":       {"ru": "Открыть в Google Картах", "en": "Open in Google Maps", "ar": "فتح في خرائط جوجل"},
    "leave_review":    {"ru": "Оставить отзыв в Google", "en": "Leave a review on Google", "ar": "أضف تقييمك على جوجل"},
    "share_whatsapp":  {"ru": "Поделиться мнением в WhatsApp", "en": "Share feedback on WhatsApp", "ar": "شاركنا رأيك عبر واتساب"},
    "discuss_partner":{"ru": "Обсудить сотрудничество", "en": "Discuss partnership", "ar": "تواصل للشراكة"},
}

WA_TEXT = {
    "general": {
        "ru": "Здравствуйте! У меня вопрос о MZ FOOD.",
        "en": "Hello! I have a question about MZ FOOD.",
        "ar": "مرحبًا! عندي سؤال عن MZ FOOD.",
    },
    "order": {
        "ru": "Здравствуйте! Хочу заказать еду в MZ FOOD.",
        "en": "Hello! I'd like to order food from MZ FOOD.",
        "ar": "مرحبًا! أرغب في طلب أكل من MZ FOOD.",
    },
    "partner": {
        "ru": "Здравствуйте! Я представляю отель/туристическую компанию, хочу обсудить сотрудничество с MZ FOOD.",
        "en": "Hello! I represent a hotel/tour company and would like to discuss a partnership with MZ FOOD.",
        "ar": "مرحبًا! أمثل فندقًا/شركة سياحية وأرغب في مناقشة تعاون مع MZ FOOD.",
    },
    "review": {
        "ru": "Здравствуйте! Хочу поделиться впечатлением о заказе в MZ FOOD.",
        "en": "Hello! I'd like to share my feedback about my MZ FOOD order.",
        "ar": "مرحبًا! أحب أشارككم رأيي في طلبي من MZ FOOD.",
    },
    "menu_word": {
        "ru": "Меню",
        "en": "Menu",
        "ar": "المنيو",
    },
}

# ---------------------------------------------------------------------------
# Order-source attribution — appended to WhatsApp pre-filled messages so the
# MZ FOOD team can tell, at a glance inside WhatsApp, that an inquiry came
# from the website (and exactly which page) rather than from Google Business
# Profile, Instagram, or a walk-in. Keep this short and in the visitor's own
# language so it doesn't look out of place in the message they send.
SOURCE_TAG = {
    "ru": "\n\n[Сайт mzfoodmakkah.com — страница «{source}»]",
    "en": "\n\n[Website mzfoodmakkah.com — \"{source}\" page]",
    "ar": "\n\n[موقع mzfoodmakkah.com — صفحة «{source}»]",
}
# Non-page sources (e.g. the Google Business Profile message link) that don't
# have a NAV entry — add more here if another channel gets its own tagged link.
GBP_SOURCE_LABEL = {"ru": "Google Business Profile", "en": "Google Business Profile", "ar": "Google Business Profile"}

def _tag_message(msg, lang, page_key=None, source_label=None):
    label = source_label[lang] if source_label else (NAV[page_key][lang] if page_key else None)
    if not label:
        return msg
    return msg + SOURCE_TAG[lang].format(source=label)

def wa_link(text_key, page_key=None, source_label=None):
    """Build the wa.me link for every language. Pass page_key (a NAV key, e.g.
    "menu", "home", "hotel_delivery") so the team can see which page an order
    or inquiry came from, or source_label (an {lang: text} dict) for a
    non-page source such as Google Business Profile."""
    from urllib.parse import quote
    text = WA_TEXT[text_key]
    out = {}
    for lang in LANGS:
        msg = _tag_message(text[lang], lang, page_key, source_label)
        out[lang] = f"https://wa.me/{CONTACT['whatsapp_number']}?text={quote(msg)}"
    return out

def wa_link_dish(dish_name_by_lang, weight_by_lang, price_sar, page_key=None, source_label=None):
    """Pre-filled WhatsApp message for a specific dish order button, tagged
    with the page it was ordered from (see wa_link)."""
    from urllib.parse import quote
    templates = {
        "ru": "Здравствуйте! Хочу заказать: {name}{weight} — {price} SAR.",
        "en": "Hello! I'd like to order: {name}{weight} — {price} SAR.",
        "ar": "مرحبًا! أرغب أطلب: {name}{weight} — {price} ريال سعودي.",
    }
    out = {}
    for lang in LANGS:
        w = f" ({weight_by_lang[lang]})" if weight_by_lang.get(lang) else ""
        msg = templates[lang].format(name=dish_name_by_lang[lang], weight=w, price=price_sar)
        msg = _tag_message(msg, lang, page_key, source_label)
        out[lang] = f"https://wa.me/{CONTACT['whatsapp_number']}?text={quote(msg)}"
    return out

SITE_TITLE = {"ru": "MZ FOOD", "en": "MZ FOOD", "ar": "MZ FOOD"}
TAGLINE = {"ru": "MAKKAH MADE", "en": "MAKKAH MADE", "ar": "MAKKAH MADE"}

# ---------------------------------------------------------------------------
# MENU — reconciled against the corrected Google Business Profile (14 Sep 2026).
# "Хычины с мясом" was confirmed removed from the real menu (wrong item) and is
# NOT included here. Two data conflicts between the old website and the current
# Google Business Profile are flagged below with NOTE — resolved using the GBP
# value (actively maintained by the owner) but must be confirmed by the client.
# ---------------------------------------------------------------------------
MENU_CATEGORIES = [
    {
        "key": "hot",
        "name": {"ru": "Горячие блюда", "en": "Hot Dishes", "ar": "أطباق ساخنة"},
        "items": [
            {"key": "zhizhig_galnash", "name": {"ru": "Жижиг-галнаш", "en": "Zhizhig-Galnash", "ar": "جيجيج-غالناش"},
             "weight": {"ru": "", "en": "", "ar": ""}, "price": 70, "image": "zhizhig_galnash.jpg"},
            {"key": "galnash_chicken", "name": {"ru": "Галнаш с курицей", "en": "Chicken Galnash", "ar": "غالناش بالدجاج"},
             "weight": {"ru": "Курица 300 г · галнаш 300 г · берам 400 г", "en": "Chicken 300 g · galnash 300 g · beram 400 g", "ar": "دجاج 300 جم · غالناش 300 جم · بيرام 400 جم"}, "price": 50, "image": "galnash_chicken.jpg"},
            {"key": "borsch", "name": {"ru": "Борщ", "en": "Borscht", "ar": "بورش"},
             "weight": {"ru": "500 мл", "en": "500 ml", "ar": "500 مل"}, "price": 30, "image": "borsch.jpg"},
            {"key": "lagman", "name": {"ru": "Лагман", "en": "Lagman", "ar": "لغمان"},
             "weight": {"ru": "500 мл", "en": "500 ml", "ar": "500 مل"}, "price": 35, "image": "lagman.jpg"},
            {"key": "kotlety", "name": {"ru": "Котлеты с пюре", "en": "Meat Cutlets with Mashed Potato", "ar": "كفتة مع بيوريه بطاطس"},
             "weight": {"ru": "2 котлеты по 100 г + пюре 250 г", "en": "2 cutlets 100 g + mash 250 g", "ar": "قطعتان 100 جم + بيوريه 250 جم"}, "price": 35, "image": "kotlety.jpg"},
            {"key": "plov_sweet", "name": {"ru": "Сладкий плов с сухофруктами", "en": "Sweet Plov with Dried Fruit", "ar": "بلوف حلو بالفواكه المجففة"},
             "weight": {"ru": "400 г", "en": "400 g", "ar": "400 جم"}, "price": 30, "image": "plov_sweet.jpg"},
            {"key": "manty", "name": {"ru": "Манты", "en": "Manty", "ar": "مانتي"},
             "weight": {"ru": "11 шт", "en": "11 pcs", "ar": "11 قطعة"}, "price": 35, "image": "manty.jpg"},
            {"key": "pelmeni", "name": {"ru": "Пельмени", "en": "Pelmeni", "ar": "بيلميني"},
             "weight": {"ru": "с бульоном или без", "en": "with or without broth", "ar": "بمرقة أو بدونها"}, "price": 35, "image": "pelmeni.jpg"},
        ],
    },
    {
        "key": "bread",
        "name": {"ru": "Лепёшки и блины", "en": "Flatbreads & Pancakes", "ar": "أرغفة وفطائر"},
        "items": [
            {"key": "khingalsh", "name": {"ru": "Хингалш", "en": "Khingalsh", "ar": "خينغالش"},
             "weight": {"ru": "2 шт", "en": "2 pcs", "ar": "قطعتان"}, "price": 25, "image": "khingalsh.jpg"},
            {"key": "bliny_myaso", "name": {"ru": "Блины с мясом", "en": "Pancakes with Meat", "ar": "فطائر باللحم"},
             "weight": {"ru": "3 шт", "en": "3 pcs", "ar": "3 قطع"}, "price": 35, "image": "bliny_myaso.jpg"},
            {"key": "bliny_dzhem", "name": {"ru": "Блины с джемом", "en": "Pancakes with Jam", "ar": "فطائر بالمربى"},
             "weight": {"ru": "5 шт", "en": "5 pcs", "ar": "5 قطع"}, "price": 25, "image": "bliny_dzhem.jpg"},
            {"key": "bliny_smetana", "name": {"ru": "Блины со сметаной", "en": "Pancakes with Sour Cream", "ar": "فطائر بالقشدة الحامضة"},
             "weight": {"ru": "5 шт", "en": "5 pcs", "ar": "5 قطع"}, "price": 25, "image": "bliny_smetana.jpg"},
            {"key": "khokham", "name": {"ru": "Хьокхам", "en": "Khokham", "ar": "خوخام"},
             "weight": {"ru": "", "en": "", "ar": ""}, "price": 3, "image": "khokham.jpg"},
            {"key": "chepalgash", "name": {"ru": "Чепалгаш", "en": "Chepalgash", "ar": "تشيبالغاش"},
             "weight": {"ru": "", "en": "", "ar": ""}, "price": 25, "image": "chepalgash.jpg"},
            {"key": "to_beram", "name": {"ru": "ТӀо-берам сет", "en": "To-Beram Set", "ar": "طقم تو-بيرام"},
             "weight": {"ru": "", "en": "", "ar": ""}, "price": 45, "image": "to_beram.jpg"},
        ],
    },
    {
        "key": "salads",
        "name": {"ru": "Салаты", "en": "Salads", "ar": "سلطات"},
        "items": [
            {"key": "vinegret", "name": {"ru": "Винегрет", "en": "Vinaigrette Salad", "ar": "سلطة فينيغريت"},
             "weight": {"ru": "350 г", "en": "350 g", "ar": "350 جم"}, "price": 25, "image": "vinegret.jpg"},
        ],
    },
    {
        "key": "drinks",
        "name": {"ru": "Напитки", "en": "Drinks", "ar": "مشروبات"},
        "items": [
            {"key": "kompot", "name": {"ru": "Компот из сухофруктов", "en": "Dried Fruit Compote", "ar": "كمبوت الفواكه المجففة"},
             "weight": {"ru": "1 л", "en": "1 L", "ar": "1 لتر"}, "price": 18, "image": "kompot.jpg"},
            {"key": "cold_brew_pomegranate", "name": {"ru": "Колд брю — гранатовый", "en": "Cold Brew — Pomegranate", "ar": "كولد برو — رمان"},
             "weight": {"ru": "250 мл", "en": "250 ml", "ar": "250 مل"}, "price": 20, "image": "cold_brew_pomegranate.jpg"},
            {"key": "cold_brew_berries", "name": {"ru": "Колд брю — ягодный", "en": "Cold Brew — Berry", "ar": "كولد برو — توت"},
             "weight": {"ru": "250 мл", "en": "250 ml", "ar": "250 مل"}, "price": 20, "image": "cold_brew_berries.jpg"},
            {"key": "kinza", "name": {"ru": "Kinza (Cola / Orange)", "en": "Kinza (Cola / Orange)", "ar": "كينزا (كولا / أورانج)"},
             "weight": {"ru": "банка", "en": "can", "ar": "علبة"}, "price": 4, "image": "kinza.jpg"},
        ],
    },
]

# Off-menu item with unconfirmed price — kept honest, not invented.
KUNAFA = {"ru": "Кунафа", "en": "Kunafa", "ar": "كنافة"}

# Popular dishes shown on the homepage (subset of the real menu above).
POPULAR_DISH_KEYS = ["zhizhig_galnash", "galnash_chicken", "borsch", "lagman", "khingalsh", "bliny_myaso"]

HERO = {
    "eyebrow": {
        "ru": "Ресторан домашней кухни в Мекке",
        "en": "A home-style restaurant in Makkah",
        "ar": "مطعم بيتي في مكة",
    },
    "h1": {
        "ru": "Вкус дома в сердце Мекки",
        "en": "The taste of home in the heart of Makkah",
        "ar": "طعم البيت في قلب مكة",
    },
    "sub": {
        "ru": "Ресторан и доставка домашней халяльной еды в Мекке — русская, чеченская, кавказская и узбекская кухня для русскоязычных гостей, паломников и путешественников из России, Чечни, Кавказа и стран СНГ.",
        "en": "A restaurant and delivery for home-style halal food in Makkah — Russian, Chechen, Caucasian and Uzbek cuisine for Russian-speaking guests, pilgrims and travelers from Russia, Chechnya, the Caucasus and the CIS.",
        "ar": "مطعم وتوصيل أكل بيتي حلال في مكة المكرمة — مطبخ روسي وشيشاني وقوقازي وأوزبكي لضيوف روسيا والشيشان والقوقاز ودول رابطة الدول المستقلة، وحجاج ومعتمرين ناطقين بالروسية.",
    },
    "badges": {
        "makkah": {"ru": "Мекка", "en": "Makkah", "ar": "مكة"},
        "delivery": {"ru": "Доставка", "en": "Delivery", "ar": "توصيل"},
        "whatsapp": {"ru": "WhatsApp", "en": "WhatsApp", "ar": "واتساب"},
    },
}

WHY_MZFOOD = [
    {"icon": "home", "title": {"ru": "Знакомый вкус вдали от дома", "en": "A familiar taste far from home", "ar": "طعم مألوف بعيدًا عن البيت"},
          "text": {"ru": "Борщ, плов, хингалш, лагман — блюда, к которым вы привыкли.", "en": "Borscht, plov, khingalsh, lagman — the dishes you already know.", "ar": "بورش، بلوف، خينغالش، لغمان — أطباق أنت متعود عليها."}},
    {"icon": "chef", "title": {"ru": "Готовим в Мекке", "en": "Cooked fresh in Makkah", "ar": "نطبخ في مكة"},
     "text": {"ru": "Halal-еда, приготовленная на месте, а не разогретые полуфабрикаты.", "en": "Halal food prepared here, not reheated ready-meals.", "ar": "أكل حلال يُحضّر في المكان، مش أكل جاهز مسخّن."}},
    {"icon": "truck", "title": {"ru": "Доставка", "en": "Delivery", "ar": "توصيل"},
     "text": {"ru": "По Мекке и в отели — заказ принимаем через WhatsApp.", "en": "Across Makkah and to hotels — order directly on WhatsApp.", "ar": "لكل مكة وللفنادق — الطلب مباشرة عبر واتساب."}},
    {"icon": "users", "title": {"ru": "Для гостей и паломников", "en": "For guests and pilgrims", "ar": "للضيوف والحجاج"},
     "text": {"ru": "Готовим и на одного человека, и на большую группу.", "en": "We cook for a single guest or a whole group.", "ar": "نطبخ لشخص واحد ولمجموعات كبيرة."}},
]

BRAND_STORY = {
    "title": {"ru": "MZ FOOD — вкус дома, пока вы в гостях у Мекки", "en": "MZ FOOD — the taste of home while you're a guest of Makkah", "ar": "MZ FOOD — طعم البيت وأنت ضيف على مكة"},
    "text": {
        "ru": "MZ FOOD готовит домашнюю халяльную еду для гостей, которым важен знакомый вкус, — семей, паломников и путешественников из России, Чечни, Кавказа и стран СНГ. Мы делаем ставку на качество, привычные блюда и быстрый заказ, а не на громкие обещания.",
        "en": "MZ FOOD cooks home-style halal food for guests who value a familiar taste — families, pilgrims and travelers from Russia, Chechnya, the Caucasus and the CIS. We focus on quality, familiar dishes and a fast order — not big promises.",
        "ar": "تُعِدّ MZ FOOD أكلًا بيتيًا حلالًا لضيوف يهمهم الطعم المألوف — عائلات وحجاج ومسافرين من روسيا والشيشان والقوقاز ودول رابطة الدول المستقلة. تركيزنا على الجودة والأطباق المألوفة وسرعة الطلب، مش على وعود كبيرة.",
    },
}

HOW_TO_ORDER = [
    {"n": 1, "title": {"ru": "Выберите блюда", "en": "Choose your dishes", "ar": "اختر أطباقك"},
     "text": {"ru": "Посмотрите меню на сайте или напишите «Меню» в WhatsApp.", "en": "Browse the menu on the site or send \"Menu\" on WhatsApp.", "ar": "تصفح المنيو في الموقع أو اكتب «المنيو» في واتساب."}},
    {"n": 2, "title": {"ru": "Отправьте заказ в WhatsApp", "en": "Send your order on WhatsApp", "ar": "أرسل طلبك عبر واتساب"},
     "text": {"ru": "Мы подтвердим состав, цену и время.", "en": "We'll confirm items, price and timing.", "ar": "هنأكدلك الأصناف والسعر والوقت."}},
    {"n": 3, "title": {"ru": "Получите доставку", "en": "Get your delivery", "ar": "استلم طلبك"},
     "text": {"ru": "По Мекке и в отели, включая период Умры и Хаджа.", "en": "Across Makkah and to hotels, including during Umrah and Hajj.", "ar": "في مكة وللفنادق، حتى في مواسم العمرة والحج."}},
]

REVIEWS_EMPTY = {
    "title": {"ru": "Отзывы наших гостей", "en": "What our guests say", "ar": "آراء ضيوفنا"},
    "text": {
        "ru": "MZ FOOD — молодой бренд, и мы только начинаем собирать отзывы в Google. Мы намеренно не публикуем здесь ничего, кроме реальных слов наших гостей — этот раздел заполнится, как только появятся первые оценки.",
        "en": "MZ FOOD is a young brand, and we're just starting to collect reviews on Google. We deliberately publish nothing here except our guests' real words — this section will fill in as soon as the first ratings arrive.",
        "ar": "MZ FOOD براند جديد، ولسه بنبدأ نجمع تقييمات على جوجل. عن قصد إحنا مش بننشر هنا غير كلام ضيوفنا الحقيقي — القسم ده هيتملى أول ما توصل أول تقييمات.",
    },
}

FINAL_CTA = {
    "title": {"ru": "Хотите заказать?", "en": "Ready to order?", "ar": "عايز تطلب؟"},
    "text": {
        "ru": "Напишите нам в WhatsApp — поможем выбрать и оформим заказ.",
        "en": "Message us on WhatsApp — we'll help you choose and place the order.",
        "ar": "ابعتلنا رسالة على واتساب — هنساعدك تختار ونجهز طلبك.",
    },
}

ABOUT_PRINCIPLES = [
    {"title": {"ru": "Халяль без вопросов", "en": "Halal, no exceptions", "ar": "حلال من غير أي استفسار"},
     "text": {"ru": "Мы готовим только халяльную еду — это не преимущество, а обязательное условие.", "en": "We cook only halal food — not a selling point, a baseline requirement.", "ar": "إحنا بنطبخ أكل حلال بس — ده مش ميزة، ده شرط أساسي."}},
    {"title": {"ru": "Домашний вкус", "en": "Home-style taste", "ar": "طعم بيتي"},
     "text": {"ru": "Рецепты, привычные гостям из России, Чечни, Кавказа и стран СНГ — не адаптация под туриста.", "en": "Recipes familiar to guests from Russia, Chechnya, the Caucasus and the CIS — not adapted for tourists.", "ar": "وصفات مألوفة لضيوف روسيا والشيشان والقوقاز ودول رابطة الدول المستقلة — مش نسخة موجهة للسياح."}},
    {"title": {"ru": "Простой заказ", "en": "A simple order", "ar": "طلب بسيط"},
     "text": {"ru": "Всё общение — на русском языке, через WhatsApp, без сложных форм и приложений.", "en": "All communication happens on WhatsApp, in Russian — no complicated forms or apps.", "ar": "كل التواصل عبر واتساب باللغة الروسية، من غير نماذج أو تطبيقات معقدة."}},
    {"title": {"ru": "Для гостя и для группы", "en": "For one guest or a whole group", "ar": "للضيف الفردي وللمجموعات"},
     "text": {"ru": "Готовим и на одного человека, и на большую паломническую группу.", "en": "We cook for a single guest and for large pilgrimage groups alike.", "ar": "بنطبخ للفرد وللمجموعات الكبيرة من الحجاج بنفس الاهتمام."}},
]

DELIVERY_AREAS = [
    {"title": {"ru": "По всей Мекке", "en": "Across all of Makkah", "ar": "في كل مكة"},
     "text": {"ru": "Доставляем по адресам в Мекке, включая период Умры и Хаджа, когда город особенно оживлён.", "en": "We deliver across Makkah, including during Umrah and Hajj when the city is busiest.", "ar": "بنوصل لعناوين في مكة، حتى في مواسم العمرة والحج لما المدينة بتكون مزدحمة."}},
    {"title": {"ru": "В отель", "en": "To your hotel", "ar": "للفندق"},
     "text": {"ru": "Доставляем гостям, которые остановились в отелях рядом с Харамом и в других районах Мекки.", "en": "We deliver to guests staying in hotels near the Haram and across other areas of Makkah.", "ar": "بنوصل للضيوف النازلين في فنادق قريبة من الحرم وفي باقي أحياء مكة."}},
    {"title": {"ru": "Групповые заказы", "en": "Group orders", "ar": "طلبات المجموعات"},
     "text": {"ru": "Работаем с семьями, паломническими группами и руководителями групп — заказ на несколько человек сразу.", "en": "We work with families, pilgrimage groups and group leaders — one order for many people at once.", "ar": "بنشتغل مع العائلات ومجموعات الحجاج وقادة المجموعات — طلب واحد لعدد كبير من الأشخاص."}},
]

DELIVERY_STEPS = [
    {"n": 1, "text": {"ru": f"Напишите слово «Меню» на {CONTACT['phone_display']}", "en": f"Send the word \"Menu\" to {CONTACT['phone_display']}", "ar": f"اكتب كلمة «المنيو» على {CONTACT['phone_display']}"}},
    {"n": 2, "text": {"ru": "Выберите блюда — поможем определиться с выбором", "en": "Choose your dishes — we'll help you decide", "ar": "اختار الأطباق — هنساعدك تحدد اختيارك"}},
    {"n": 3, "text": {"ru": "Укажите адрес или отель — доставим заказ", "en": "Share your address or hotel — we'll deliver", "ar": "ابعت العنوان أو اسم الفندق — وهنوصل الطلب"}},
]

HOTELS_TEASER = {
    "title": {"ru": "Отелям и группам", "en": "Hotels & groups", "ar": "للفنادق والمجموعات"},
    "text": {
        "ru": "Работаем с руководителями паломнических групп, туроператорами и отелями — организуем питание для гостей напрямую.",
        "en": "We work with pilgrimage group leaders, tour operators and hotels — arranging meals for guests directly.",
        "ar": "بنشتغل مع قادة مجموعات الحج والمعتمرين ومنظمي الرحلات والفنادق — بننظم وجبات للضيوف مباشرة.",
    },
}

# ---------------------------------------------------------------------------
# Non-branded SEO landing pages (added 15 Sep 2026).
# Goal: appear for searchers who don't know "MZ FOOD" yet and search by cuisine
# or dish instead (see seo-strategy doc, section 4). Content is genuinely
# different from the homepage/menu (not duplicate content), uses only real
# menu items already listed in MENU_CATEGORIES above, and is written naturally
# rather than keyword-stuffed.
# ---------------------------------------------------------------------------
UZBEK_CUISINE_PAGE = {
    "h1": {
        "ru": "Узбекская кухня в Мекке: плов и лагман",
        "en": "Uzbek & Central Asian Food in Makkah: Plov and Lagman",
        "ar": "المطبخ الأوزبكي في مكة: بلوف ولغمان",
    },
    "kicker": {"ru": "Мекка", "en": "Makkah", "ar": "مكة"},
    "intro": {
        "ru": "Многие блюда, которые готовит MZ FOOD, — общие для русской, чеченской, кавказской и среднеазиатской кухни. Поэтому гости из Узбекистана, Таджикистана и Киргизстана тоже находят у нас знакомый вкус. Если вы ищете узбекскую кухню в Мекке или привычный плов, — вот несколько блюд, которые стоит попробовать.",
        "en": "Many of the dishes MZ FOOD cooks are shared across Russian, Chechen, Caucasian and Central Asian cuisine. That's why guests from Uzbekistan, Tajikistan and Kyrgyzstan often find a familiar taste here too. If you're looking for Uzbek food in Makkah or a plov you already know, here are a few dishes worth trying.",
        "ar": "كتير من الأطباق اللي بتعملها MZ FOOD مشتركة بين المطبخ الروسي والشيشاني والقوقازي وآسيا الوسطى. عشان كده ضيوف من أوزبكستان وطاجيكستان وقيرغيزستان بيلاقوا عندنا طعم مألوف. لو بتدوّر على أكل أوزبكي في مكة أو بلوف تعرفه كويس، دول كام طبق يستاهلوا التجربة.",
    },
    "dish_keys": ["manty", "lagman", "plov_sweet"],
    "note": {
        "ru": "Мы не позиционируем себя как узбекский ресторан — MZ FOOD готовит русскую, чеченскую и кавказскую кухню, часть блюд которой знакома и гостям из Центральной Азии.",
        "en": "We don't present ourselves as an Uzbek restaurant — MZ FOOD cooks Russian, Chechen and Caucasian food, and some of it happens to be familiar to guests from Central Asia too.",
        "ar": "احنا مش بنقدّم نفسنا كمطعم أوزبكي — MZ FOOD بتطبخ أكل روسي وشيشاني وقوقازي، وجزء منه بيبقى مألوف كمان لضيوف آسيا الوسطى.",
    },
    "closing_title": {"ru": "Хотите попробовать?", "en": "Want to try it?", "ar": "عايز تجرب؟"},
    "closing_text": {
        "ru": "Напишите нам в WhatsApp — поможем выбрать и оформим доставку.",
        "en": "Message us on WhatsApp — we'll help you choose and arrange delivery.",
        "ar": "ابعتلنا واتساب — هنساعدك تختار ونظبطلك التوصيل.",
    },
    "related": ["plov", "lagman", "chechen_cuisine"],
}

PLOV_PAGE = {
    "h1": {
        "ru": "Плов в Мекке",
        "en": "Plov in Makkah",
        "ar": "بلوف في مكة",
    },
    "kicker": {"ru": "Мекка", "en": "Makkah", "ar": "مكة"},
    "intro": {
        "ru": "Плов — одно из самых узнаваемых блюд узбекской, таджикской и в целом среднеазиатской кухни, но его так же готовят и любят в Чечне, на Кавказе и в России. В MZ FOOD плов готовят сладким — с сухофруктами, по домашнему рецепту. Из той же кухни — манты, которые тоже есть в нашем меню.",
        "en": "Plov is one of the most recognizable dishes of Uzbek, Tajik and Central Asian cuisine in general, but it's also cooked and loved in Chechnya, the Caucasus and Russia. MZ FOOD cooks a sweet plov with dried fruit, made the home-style way. From the same cuisine — manty, also on our menu.",
        "ar": "البلوف من أشهر أطباق المطبخ الأوزبكي والطاجيكي وآسيا الوسطى بشكل عام، لكنه كمان معروف ومحبوب في الشيشان والقوقاز وروسيا. في MZ FOOD بنعمل بلوف حلو بالفواكه المجففة، بوصفة بيتية. ومن نفس المطبخ — مانتي، وموجودة كمان في المنيو عندنا.",
    },
    "dish_keys": ["plov_sweet", "manty"],
    "closing_title": {"ru": "Заказать плов", "en": "Order plov", "ar": "اطلب بلوف"},
    "closing_text": {
        "ru": "Заказ принимаем через WhatsApp — доставка по Мекке и в отели.",
        "en": "We take orders on WhatsApp — delivery across Makkah and to hotels.",
        "ar": "بنستقبل الطلبات عبر واتساب — توصيل في كل مكة وللفنادق.",
    },
    "related": ["uzbek_cuisine", "lagman"],
}

RUSSIAN_CUISINE_PAGE = {
    "h1": {
        "ru": "Русская кухня в Мекке: борщ, котлеты и другие домашние блюда",
        "en": "Russian Food in Makkah: Borscht, Cutlets & Home-Style Dishes",
        "ar": "المطبخ الروسي في مكة: بورش وكفتة وأطباق بيتية تانية",
    },
    "kicker": {"ru": "Мекка", "en": "Makkah", "ar": "مكة"},
    "intro": {
        "ru": "Если вы скучаете по вкусу борща, котлет с пюре или винегрета — MZ FOOD готовит настоящую русскую домашнюю кухню прямо в Мекке. Мы понимаем, как важно найти привычный вкус во время Умры или Хаджа, когда вы далеко от дома.",
        "en": "If you're missing the taste of borscht, cutlets with mashed potato, or a good vinaigrette salad, MZ FOOD cooks real Russian home-style food right here in Makkah. We understand how much a familiar taste matters during Umrah or Hajj, far from home.",
        "ar": "لو مشتاق لطعم البورش أو الكفتة مع البيوريه أو سلطة الفينيغريت، MZ FOOD بتطبخ أكل روسي بيتي حقيقي هنا في مكة. إحنا فاهمين قد إيه الطعم المألوف مهم وانت بعيد عن بيتك في العمرة أو الحج.",
    },
    "dish_keys": ["borsch", "kotlety", "vinegret", "bliny_myaso"],
    "closing_title": {"ru": "Заказать русскую еду в Мекке", "en": "Order Russian food in Makkah", "ar": "اطلب أكل روسي في مكة"},
    "closing_text": {
        "ru": "Пишите нам в WhatsApp — на русском языке, доставка по Мекке и в отели.",
        "en": "Message us on WhatsApp — we speak Russian, with delivery across Makkah and to hotels.",
        "ar": "ابعتلنا واتساب — بنتكلم روسي، وبنوصل في كل مكة وللفنادق.",
    },
    "related": ["chechen_cuisine", "hotel_delivery"],
}

CHECHEN_CUISINE_PAGE = {
    "h1": {
        "ru": "Чеченская и кавказская кухня в Мекке: жижиг-галнаш и хингалш",
        "en": "Chechen & Caucasian Food in Makkah: Zhizhig-Galnash and Khingalsh",
        "ar": "المطبخ الشيشاني والقوقازي في مكة: جيجيج-غالناش وخينغالش",
    },
    "kicker": {"ru": "Мекка", "en": "Makkah", "ar": "مكة"},
    "intro": {
        "ru": "MZ FOOD готовит настоящие чеченские и кавказские блюда — жижиг-галнаш, хингалш и лагман, который тоже любят на Кавказе. Знакомый вкус для гостей из Чечни, Дагестана и всего Северного Кавказа, приехавших в Мекку на Умру или Хадж.",
        "en": "MZ FOOD cooks real Chechen and Caucasian dishes — zhizhig-galnash, khingalsh, and lagman, which is loved across the Caucasus too. A familiar taste for guests from Chechnya, Dagestan and the wider North Caucasus visiting Makkah for Umrah or Hajj.",
        "ar": "MZ FOOD بتطبخ أطباق شيشانية وقوقازية حقيقية — جيجيج-غالناش، خينغالش، ولغمان اللي كمان بيتحبه في القوقاز. طعم مألوف لضيوف من الشيشان وداغستان وشمال القوقاز جايين مكة للعمرة أو الحج.",
    },
    "dish_keys": ["zhizhig_galnash", "khingalsh", "lagman"],
    "closing_title": {"ru": "Заказать чеченскую кухню", "en": "Order Chechen food", "ar": "اطلب أكل شيشاني"},
    "closing_text": {
        "ru": "Пишите нам в WhatsApp — доставка по Мекке и в отели.",
        "en": "Message us on WhatsApp — delivery across Makkah and to hotels.",
        "ar": "ابعتلنا واتساب — بنوصل في كل مكة وللفنادق.",
    },
    "related": ["russian_cuisine", "uzbek_cuisine", "lagman"],
}

LAGMAN_PAGE = {
    "h1": {
        "ru": "Лагман в Мекке",
        "en": "Lagman in Makkah",
        "ar": "لغمان في مكة",
    },
    "kicker": {"ru": "Мекка", "en": "Makkah", "ar": "مكة"},
    "intro": {
        "ru": "Лагман — сытное блюдо с лапшой, мясом и овощами в наваристом бульоне, которое одинаково любят в Узбекистане, Таджикистане, на Кавказе и в Чечне. В MZ FOOD лагман готовят по традиционному рецепту — домашняя лапша, мясо и насыщенный бульон, а не быстрый суп-полуфабрикат.",
        "en": "Lagman is a hearty noodle dish with meat and vegetables in a rich broth, loved equally in Uzbekistan, Tajikistan, the Caucasus and Chechnya. MZ FOOD cooks lagman the traditional way — home-style noodles, real meat and a rich broth, not a quick instant soup.",
        "ar": "اللغمان طبق شهي من الشعرية واللحمة والخضار في شوربة غنية، محبوب بنفس القدر في أوزبكستان وطاجيكستان والقوقاز والشيشان. في MZ FOOD بنعمل اللغمان بالطريقة التقليدية — شعرية بيتي ولحمة حقيقية وشوربة غنية، مش شوربة سريعة جاهزة.",
    },
    "dish_keys": ["lagman"],
    "closing_title": {"ru": "Заказать лагман", "en": "Order lagman", "ar": "اطلب لغمان"},
    "closing_text": {
        "ru": "Заказ принимаем через WhatsApp — доставка по Мекке и в отели.",
        "en": "We take orders on WhatsApp — delivery across Makkah and to hotels.",
        "ar": "بنستقبل الطلبات عبر واتساب — توصيل في كل مكة وللفنادق.",
    },
    "related": ["chechen_cuisine", "uzbek_cuisine"],
}

HOTEL_DELIVERY_PAGE = {
    "h1": {
        "ru": "Доставка еды в отель и для групп в Мекке",
        "en": "Hotel & Group Food Delivery in Makkah",
        "ar": "توصيل الأكل للفندق والمجموعات في مكة",
    },
    "kicker": {"ru": "Мекка", "en": "Makkah", "ar": "مكة"},
    "intro": {
        "ru": "Если вы остановились в отеле рядом с Харамом или организуете питание для паломнической группы, MZ FOOD доставит домашнюю халяльную еду прямо к вам — без похода по городу и поиска ресторана. Работаем с индивидуальными гостями, семьями, группами и их руководителями, а также с туроператорами и отелями.",
        "en": "If you're staying at a hotel near the Haram or organizing meals for a pilgrimage group, MZ FOOD delivers home-style halal food straight to you — no need to search the city for a restaurant. We work with individual guests, families, groups and their leaders, as well as tour operators and hotels.",
        "ar": "لو نازل في فندق قريب من الحرم أو بتنظّم أكل لمجموعة حجاج، MZ FOOD هتوصلك أكل بيتي حلال لحد عندك — من غير ما تدوّر على مطعم في المدينة. بنشتغل مع الضيوف الأفراد والعائلات والمجموعات وقادتها، وكمان مع منظمي الرحلات والفنادق.",
    },
    "dish_keys": ["borsch", "zhizhig_galnash", "manty"],
    "closing_title": {"ru": "Организовать доставку в отель", "en": "Arrange hotel delivery", "ar": "نظّم توصيل للفندق"},
    "closing_text": {
        "ru": "Напишите нам в WhatsApp название отеля и количество гостей — подготовим заказ и доставим вовремя.",
        "en": "Message us on WhatsApp with your hotel name and guest count — we'll prepare and deliver on time.",
        "ar": "ابعتلنا واتساب باسم الفندق وعدد الضيوف — هنجهز الطلب ونوصله في الميعاد.",
    },
    "related": ["russian_cuisine", "chechen_cuisine"],
}

META = {
    "home": {
        "title": {
            "ru": "MZ FOOD — ресторан: русская, чеченская, кавказская и узбекская еда в Мекке",
            "en": "MZ FOOD — Restaurant: Russian, Chechen, Caucasian & Uzbek Food in Makkah",
            "ar": "MZ FOOD — مطعم أكل روسي وشيشاني وقوقازي وأوزبكي في مكة",
        },
        "desc": {
            "ru": "Ресторан и доставка домашней халяльной еды в Мекке для русскоязычных гостей, паломников и путешественников из России, Чечни, Кавказа, Узбекистана и СНГ. Заказ через WhatsApp.",
            "en": "A restaurant and delivery for home-style halal food in Makkah for Russian-speaking guests, pilgrims and travelers from Russia, Chechnya, the Caucasus, Uzbekistan and the CIS. Order on WhatsApp.",
            "ar": "مطعم وتوصيل أكل بيتي حلال في مكة لضيوف روسيا والشيشان والقوقاز وأوزبكستان ودول رابطة الدول المستقلة، وحجاج ومعتمرين ناطقين بالروسية. الطلب عبر واتساب.",
        },
    },
    "menu": {
        "title": {"ru": "Меню — русская, чеченская и кавказская кухня в Мекке — MZ FOOD",
                  "en": "Menu — Russian, Chechen & Caucasian Cuisine in Makkah — MZ FOOD",
                  "ar": "المنيو — مطبخ روسي وشيشاني وقوقازي في مكة — MZ FOOD"},
        "desc": {"ru": "Полное меню MZ FOOD: жижиг-галнаш, борщ, плов, лагман, манты, хингалш и другие домашние блюда. Все цены в риалах.",
                  "en": "The full MZ FOOD menu: zhizhig-galnash, borscht, plov, lagman, manty, khingalsh and other home-style dishes. All prices in SAR.",
                  "ar": "منيو MZ FOOD الكامل: جيجيج-غالناش، بورش، بلوف، لغمان، مانتي، خينغالش وأطباق بيتية تانية. كل الأسعار بالريال السعودي."},
    },
    "about": {
        "title": {"ru": "О нас — MZ FOOD в Мекке", "en": "About MZ FOOD in Makkah", "ar": "من نحن — MZ FOOD في مكة"},
        "desc": {"ru": "MZ FOOD готовит домашнюю халяльную еду в Мекке для русскоязычных гостей, паломников из Чечни, Кавказа и стран СНГ.",
                  "en": "MZ FOOD cooks home-style halal food in Makkah for Russian-speaking guests and pilgrims from Chechnya, the Caucasus and the CIS.",
                  "ar": "تُعِدّ MZ FOOD أكلًا بيتيًا حلالًا في مكة لضيوف ناطقين بالروسية وحجاج من الشيشان والقوقاز ودول رابطة الدول المستقلة."},
    },
    "delivery": {
        "title": {"ru": "Доставка еды в Мекке — MZ FOOD", "en": "Food Delivery in Makkah — MZ FOOD", "ar": "توصيل أكل في مكة — MZ FOOD"},
        "desc": {"ru": "Доставляем домашнюю халяльную еду по всей Мекке и в отели, включая период Умры и Хаджа. Заказ через WhatsApp.",
                  "en": "We deliver home-style halal food across Makkah and to hotels, including during Umrah and Hajj. Order on WhatsApp.",
                  "ar": "بنوصل أكل بيتي حلال في كل مكة وللفنادق، حتى في مواسم العمرة والحج. الطلب عبر واتساب."},
    },
    "reviews": {
        "title": {"ru": "Отзывы — MZ FOOD в Мекке", "en": "Reviews — MZ FOOD in Makkah", "ar": "التقييمات — MZ FOOD في مكة"},
        "desc": {"ru": "Отзывы гостей MZ FOOD в Мекке.", "en": "Guest reviews for MZ FOOD in Makkah.", "ar": "آراء ضيوف MZ FOOD في مكة."},
    },
    "contacts": {
        "title": {"ru": "Контакты — MZ FOOD в Мекке", "en": "Contact MZ FOOD in Makkah", "ar": "تواصل مع MZ FOOD في مكة"},
        "desc": {"ru": "Свяжитесь с MZ FOOD в Мекке: WhatsApp, телефон, адрес и Instagram.",
                  "en": "Contact MZ FOOD in Makkah: WhatsApp, phone, address and Instagram.",
                  "ar": "تواصل مع MZ FOOD في مكة: واتساب، هاتف، العنوان وإنستجرام."},
    },
    "uzbek_cuisine": {
        "title": {"ru": "Узбекская кухня в Мекке — плов, лагман | MZ FOOD",
                  "en": "Uzbek Food in Makkah — Plov & Lagman | MZ FOOD",
                  "ar": "أكل أوزبكي في مكة — بلوف ولغمان | MZ FOOD"},
        "desc": {"ru": "MZ FOOD — узбекский ресторан домашней кухни в Мекке: плов, лагман и другие блюда среднеазиатской кухни. Домашний вкус для гостей из Узбекистана, Таджикистана и Киргизстана. Заказ через WhatsApp.",
                  "en": "MZ FOOD — an Uzbek restaurant with home-style cooking in Makkah: plov, lagman and other Central Asian dishes. A familiar taste for guests from Uzbekistan, Tajikistan and Kyrgyzstan. Order on WhatsApp.",
                  "ar": "MZ FOOD — مطعم أوزبكي بيتي في مكة: بلوف ولغمان وأطباق تانية من مطبخ آسيا الوسطى. طعم بيتي مألوف لضيوف أوزبكستان وطاجيكستان وقيرغيزستان. الطلب عبر واتساب."},
    },
    "plov": {
        "title": {"ru": "Плов в Мекке — заказать с доставкой | MZ FOOD",
                  "en": "Plov in Makkah — Order with Delivery | MZ FOOD",
                  "ar": "بلوف في مكة — اطلب مع توصيل | MZ FOOD"},
        "desc": {"ru": "Сладкий плов с сухофруктами в Мекке. Домашний вкус, доставка и заказ через WhatsApp.",
                  "en": "Sweet plov with dried fruit in Makkah. Home-style taste, delivery, order on WhatsApp.",
                  "ar": "بلوف حلو بالفواكه المجففة في مكة. طعم بيتي، توصيل، والطلب عبر واتساب."},
    },
    "russian_cuisine": {
        "title": {"ru": "Русская кухня в Мекке — борщ, котлеты | MZ FOOD",
                  "en": "Russian Food in Makkah — Borscht & Cutlets | MZ FOOD",
                  "ar": "أكل روسي في مكة — بورش وكفتة | MZ FOOD"},
        "desc": {"ru": "MZ FOOD — русский ресторан домашней кухни в Мекке: борщ, котлеты с пюре, винегрет и другие блюда. Заказ через WhatsApp, доставка по городу и в отели.",
                  "en": "MZ FOOD — a Russian restaurant with home-style cooking in Makkah: borscht, cutlets with mash, vinaigrette salad and more. Order on WhatsApp, delivery across the city and to hotels.",
                  "ar": "MZ FOOD — مطعم روسي بيتي في مكة: بورش وكفتة مع بيوريه وسلطة فينيغريت وأطباق تانية. الطلب عبر واتساب، وتوصيل في المدينة والفنادق."},
    },
    "chechen_cuisine": {
        "title": {"ru": "Чеченская и кавказская кухня в Мекке — жижиг-галнаш, хингалш | MZ FOOD",
                  "en": "Chechen & Caucasian Food in Makkah — Zhizhig-Galnash, Khingalsh | MZ FOOD",
                  "ar": "أكل شيشاني وقوقازي في مكة — جيجيج-غالناش وخينغالش | MZ FOOD"},
        "desc": {"ru": "MZ FOOD — чеченский и кавказский ресторан домашней кухни в Мекке: жижиг-галнаш, хингалш, лагман и другие блюда. Заказ через WhatsApp.",
                  "en": "MZ FOOD — a Chechen and Caucasian restaurant with home-style cooking in Makkah: zhizhig-galnash, khingalsh, lagman and more. Order on WhatsApp.",
                  "ar": "MZ FOOD — مطعم شيشاني وقوقازي بيتي في مكة: جيجيج-غالناش وخينغالش ولغمان وأطباق تانية. الطلب عبر واتساب."},
    },
    "lagman": {
        "title": {"ru": "Лагман в Мекке — заказать с доставкой | MZ FOOD",
                  "en": "Lagman in Makkah — Order with Delivery | MZ FOOD",
                  "ar": "لغمان في مكة — اطلب مع توصيل | MZ FOOD"},
        "desc": {"ru": "Лагман с мясом, лапшой и наваристым бульоном в Мекке — 500 мл, 35 SAR. Домашний вкус, заказ через WhatsApp, доставка по городу и в отели.",
                  "en": "Lagman with meat, noodles and a rich broth in Makkah — 500 ml, 35 SAR. Home-style taste, order on WhatsApp, delivery across the city and to hotels.",
                  "ar": "لغمان باللحمة والشعرية وشوربة غنية في مكة — 500 مل، 35 ريال. طعم بيتي، الطلب عبر واتساب، توصيل في المدينة والفنادق."},
    },
    "hotel_delivery": {
        "title": {"ru": "Доставка еды в отель и для групп в Мекке | MZ FOOD",
                  "en": "Hotel & Group Food Delivery in Makkah | MZ FOOD",
                  "ar": "توصيل الأكل للفندق والمجموعات في مكة | MZ FOOD"},
        "desc": {"ru": "Доставляем домашнюю халяльную еду в отели Мекки и организуем питание для паломнических групп. Работаем с группами, руководителями и туроператорами. Заказ через WhatsApp.",
                  "en": "We deliver home-style halal food to hotels in Makkah and arrange meals for pilgrimage groups. We work with groups, group leaders and tour operators. Order on WhatsApp.",
                  "ar": "بنوصل أكل بيتي حلال لفنادق مكة وبننظم وجبات لمجموعات الحجاج. بنشتغل مع المجموعات وقادتها ومنظمي الرحلات. الطلب عبر واتساب."},
    },
}
