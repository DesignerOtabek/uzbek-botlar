"""Multilingual translations (UZ / RU / EN) for Uzbek Botlar."""

from __future__ import annotations

from typing import Any

SUPPORTED_LANGS = ("uz", "ru", "en")

TRANSLATIONS: dict[str, dict[str, Any]] = {
    "uz": {
        "lang_name": "O'zbekcha",
        "nav_bots": "Botlar",
        "nav_standards": "Standartlar",
        "nav_calculator": "Kalkulyator",
        "nav_order": "Buyurtma",
        "nav_admin": "Admin",
        "nav_cta": "Bog'lanish",
        "hero_eyebrow": "DUNYO STANDARTIDAGI TELEGRAM EKOTIZIMI",
        "hero_title_1": "Biznesingiz uchun",
        "hero_title_highlight": "PRO darajadagi",
        "hero_title_2": "Telegram botlar platformasi.",
        "hero_desc": (
            "Tayyor yuqori yuklamali Telegram botlarimizdan foydalaning yoki "
            "noldan Click/Payme/Stars to'lovlari, AI va Admin panelli maxsus tizim buyurtma qiling."
        ),
        "hero_btn_explore": "Botlarni ko'rish",
        "hero_btn_custom": "Bot yasatish",
        "stat_uptime": "Barqaror ishlash",
        "stat_latency": "Javob tezligi",
        "stat_bots": "Tayyor PRO botlar",
        "stat_support": "Texnik nazorat",
        "catalog_eyebrow": "BOTLAR KATALOGI",
        "catalog_title": "Sinovdan o'tgan PRO botlar",
        "catalog_subtitle": (
            "Har bir bot real yuklama, xavfsizlik va qulay interfeys talablari asosida "
            "ishlab chiqilgan."
        ),
        "search_placeholder": "Bot qidirish...",
        "cat_all": "Barchasi",
        "cat_marketplace": "Marketplace",
        "cat_automation": "Avtomatizatsiya",
        "cat_ai": "AI & Aqlli",
        "cat_media": "Media",
        "cat_fintech": "Fintech",
        "cat_custom": "Maxsus",
        "btn_open_tg": "Telegramda ochish",
        "btn_details": "PRO ma'lumot",
        "btn_quick_view": "Tezkor ko'rish",
        "empty_catalog": "Qidiruv bo'yicha bot topilmadi.",
        "standards_eyebrow": "MUHANDISLIK STANDARTI",
        "standards_title": "Nega aynan Uzbek Botlar?",
        "standards_subtitle": (
            "Biz shunchaki skript yozmaymiz — xalqaro SaaS me'yorlariga mos, "
            "xavfsiz va kengayuvchan arxitektura quramiz."
        ),
        "std_1_title": "Asinxron & Tezkor Yadro",
        "std_1_desc": "Python 3.12, Aiogram 3.x va async SQLAlchemy/PostgreSQL bilan minglab parallel so'rovlarga bardoshli tizimlar.",
        "std_2_title": "To'lov & Idempotency Xavfsizligi",
        "std_2_desc": "Click.uz, Payme.uz, Telegram Stars (XTR) va atomar balans ledgeri — takroriy yoki soxta to'lovlardan himoya.",
        "std_3_title": "Anti-Ban & Smart Scheduler",
        "std_3_desc": "Telethon MTProto sessiyalar, jitter pauzalar va FloodWait moslashuvi orqali akkauntlar xavfsizligi.",
        "std_4_title": "24/7 Cloud Deploy & Monitoring",
        "std_4_desc": "Docker, Railway, VPS Systemd, avtomatik zaxira nusxalar (backup) va Pytest avtomatik testlar.",
        "calc_eyebrow": "INTERAKTIV KALKULYATOR",
        "calc_title": "Maxsus bot narxini hisoblang",
        "calc_subtitle": (
            "Kerakli yo'nalish va modullarni tanlang — tizim taxminiy muddat va "
            "byudjetni darhol hisoblab beradi."
        ),
        "calc_type_label": "1. Bot yo'nalishini tanlang",
        "calc_modules_label": "2. Qo'shimcha PRO modullar",
        "calc_speed_label": "3. Topshirish muddati",
        "calc_speed_std": "Standart (5–10 kun)",
        "calc_speed_exp": "Ekspress (2–4 kun, +30%)",
        "calc_est_budget": "Taxminiy sarmoya",
        "calc_est_days": "Taxminiy muddat",
        "calc_days_unit": "kun",
        "calc_btn_apply": "Ushbu konfiguratsiya bilan buyurtma berish",
        "order_eyebrow": "LOYIHA BOSHLASH",
        "order_title": "Maxsus bot buyurtma qiling",
        "order_subtitle": (
            "Ma'lumotlaringizni qoldiring — so'rovingiz bazaga yoziladi va darhol "
            "Telegram orqali muhokamaga tayyor havola beriladi."
        ),
        "field_name": "Ismingiz",
        "field_tg": "Telegram @username",
        "field_phone": "Telefon raqam (ixtiyoriy)",
        "field_type": "Bot turi",
        "field_budget": "Taxminiy byudjet",
        "field_desc": "Loyiha haqida qisqacha (qanday funksiyalar kerak?)",
        "btn_submit_order": "Buyurtmani yuborish",
        "order_success_title": "Buyurtmangiz qabul qilindi!",
        "order_success_desc": "Kuzatuv kodi:",
        "order_tg_btn": "Telegramda yuborish",
        "detail_back": "Katalogga qaytish",
        "detail_features": "Asosiy Imkoniyatlar",
        "detail_architecture": "Tizim Arxitekturasi va Xavfsizlik",
        "detail_stack": "Texnologik Stek",
        "detail_faq": "Ko'p Beriladigan Savollar (FAQ)",
        "detail_order_similar": "Shunga o'xshash bot buyurtma qilish",
        "arch_uptime": "Uptime kafolati",
        "arch_latency": "O'rtacha javob",
        "arch_deploy": "Deploy muhiti",
        "arch_integrations": "Integratsiyalar",
        "arch_security": "Xavfsizlik tamoyili",
        "footer_rights": "Barcha huquqlar himoyalangan.",
        "footer_tagline": "Dunyo standartidagi Telegram botlar va avtomatizatsiya ekotizimi.",
        "status_active": "Faol (Live)",
        "status_beta": "Beta",
        "status_maintenance": "Yangilanmoqda",
    },
    "ru": {
        "lang_name": "Русский",
        "nav_bots": "Боты",
        "nav_standards": "Стандарты",
        "nav_calculator": "Калькулятор",
        "nav_order": "Заказать",
        "nav_admin": "Админ",
        "nav_cta": "Связаться",
        "hero_eyebrow": "ЭКОСИСТЕМА TELEGRAM-БОТОВ МИРОВОГО УРОВНЯ",
        "hero_title_1": "Платформа",
        "hero_title_highlight": "PRO-уровня",
        "hero_title_2": "для ваших Telegram-ботов.",
        "hero_desc": (
            "Используйте готовых высоконагруженных ботов или закажите индивидуальную "
            "систему с оплатой Click/Payme/Stars, ИИ и админ-панелью под ключ."
        ),
        "hero_btn_explore": "Смотреть ботов",
        "hero_btn_custom": "Заказать бота",
        "stat_uptime": "Стабильность",
        "stat_latency": "Скорость ответа",
        "stat_bots": "Готовых PRO-ботов",
        "stat_support": "Мониторинг",
        "catalog_eyebrow": "КАТАЛОГ БОТОВ",
        "catalog_title": "Проверенные PRO-решения",
        "catalog_subtitle": (
            "Каждый бот спроектирован с учетом высоких нагрузок, безопасности и "
            "безупречного UX."
        ),
        "search_placeholder": "Поиск бота...",
        "cat_all": "Все",
        "cat_marketplace": "Маркетплейс",
        "cat_automation": "Автоматизация",
        "cat_ai": "ИИ и Умные",
        "cat_media": "Медиа",
        "cat_fintech": "Финтех",
        "cat_custom": "Другое",
        "btn_open_tg": "Открыть в Telegram",
        "btn_details": "PRO-обзор",
        "btn_quick_view": "Быстрый просмотр",
        "empty_catalog": "По вашему запросу боты не найдены.",
        "standards_eyebrow": "ИНЖЕНЕРНЫЙ СТАНДАРТ",
        "standards_title": "Почему Uzbek Botlar?",
        "standards_subtitle": (
            "Мы создаем не просто скрипты, а масштабируемую и защищенную архитектуру "
            "по международным стандартам SaaS."
        ),
        "std_1_title": "Асинхронное быстрое ядро",
        "std_1_desc": "Python 3.12, Aiogram 3.x и async SQLAlchemy/PostgreSQL выдерживают тысячи параллельных запросов.",
        "std_2_title": "Платежная безопасность и Idempotency",
        "std_2_desc": "Click.uz, Payme.uz, Telegram Stars (XTR) и атомарный леджер баланса — полная защита от дублей.",
        "std_3_title": "Anti-Ban и Умный планировщик",
        "std_3_desc": "Telethon MTProto-сессии, случайные паузы (jitter) и адаптация к FloodWait для защиты аккаунтов.",
        "std_4_title": "24/7 Cloud Deploy и Мониторинг",
        "std_4_desc": "Docker, Railway, VPS Systemd, автоматические бэкапы и покрытие тестами Pytest.",
        "calc_eyebrow": "ИНТЕРАКТИВНЫЙ КАЛЬКУЛЯТОР",
        "calc_title": "Рассчитайте стоимость бота",
        "calc_subtitle": (
            "Выберите направление и нужные модули — система мгновенно оценит бюджет и сроки."
        ),
        "calc_type_label": "1. Выберите тип бота",
        "calc_modules_label": "2. Дополнительные PRO-модули",
        "calc_speed_label": "3. Срок запуска",
        "calc_speed_std": "Стандарт (5–10 дней)",
        "calc_speed_exp": "Экспресс (2–4 дня, +30%)",
        "calc_est_budget": "Ориентировочный бюджет",
        "calc_est_days": "Ориентировочный срок",
        "calc_days_unit": "дней",
        "calc_btn_apply": "Оформить заказ с этими параметрами",
        "order_eyebrow": "СТАРТ ПРОЕКТА",
        "order_title": "Заказать разработку бота",
        "order_subtitle": (
            "Оставьте заявку — она сохранится в базе, и вы сразу получите готовую "
            "ссылку для обсуждения в Telegram."
        ),
        "field_name": "Ваше имя",
        "field_tg": "Telegram @username",
        "field_phone": "Телефон (необязательно)",
        "field_type": "Тип бота",
        "field_budget": "Бюджет",
        "field_desc": "Кратко о проекте (какие функции нужны?)",
        "btn_submit_order": "Отправить заявку",
        "order_success_title": "Заявка успешно принята!",
        "order_success_desc": "Код отслеживания:",
        "order_tg_btn": "Написать в Telegram",
        "detail_back": "Назад в каталог",
        "detail_features": "Ключевые возможности",
        "detail_architecture": "Архитектура и безопасность",
        "detail_stack": "Технологический стек",
        "detail_faq": "Частые вопросы (FAQ)",
        "detail_order_similar": "Заказать похожего бота",
        "arch_uptime": "Гарантия Uptime",
        "arch_latency": "Средний отклик",
        "arch_deploy": "Среда деплоя",
        "arch_integrations": "Интеграции",
        "arch_security": "Принцип безопасности",
        "footer_rights": "Все права защищены.",
        "footer_tagline": "Экосистема Telegram-ботов и автоматизации мирового стандарта.",
        "status_active": "Активен (Live)",
        "status_beta": "Бета",
        "status_maintenance": "Обновляется",
    },
    "en": {
        "lang_name": "English",
        "nav_bots": "Bots",
        "nav_standards": "Standards",
        "nav_calculator": "Calculator",
        "nav_order": "Order",
        "nav_admin": "Admin",
        "nav_cta": "Contact",
        "hero_eyebrow": "WORLD-STANDARD TELEGRAM BOT ECOSYSTEM",
        "hero_title_1": "Enterprise-grade",
        "hero_title_highlight": "PRO-level",
        "hero_title_2": "Telegram bots platform.",
        "hero_desc": (
            "Launch with our battle-tested Telegram bots or commission a custom "
            "system with Click/Payme/Stars payments, AI workflows, and a live Admin Panel."
        ),
        "hero_btn_explore": "Explore Bots",
        "hero_btn_custom": "Build Custom Bot",
        "stat_uptime": "Uptime SLA",
        "stat_latency": "Response Speed",
        "stat_bots": "Production Bots",
        "stat_support": "Monitoring",
        "catalog_eyebrow": "BOT CATALOG",
        "catalog_title": "Production-ready PRO Bots",
        "catalog_subtitle": (
            "Every bot is engineered for real-world scale, strict security, and "
            "polished user experience."
        ),
        "search_placeholder": "Search bots...",
        "cat_all": "All",
        "cat_marketplace": "Marketplace",
        "cat_automation": "Automation",
        "cat_ai": "AI & Smart",
        "cat_media": "Media",
        "cat_fintech": "Fintech",
        "cat_custom": "Custom",
        "btn_open_tg": "Open in Telegram",
        "btn_details": "PRO Specs",
        "btn_quick_view": "Quick View",
        "empty_catalog": "No bots matched your search filter.",
        "standards_eyebrow": "ENGINEERING STANDARDS",
        "standards_title": "Why Uzbek Botlar?",
        "standards_subtitle": (
            "We don't ship fragile scripts — we architect resilient, audited, and "
            "scalable SaaS systems."
        ),
        "std_1_title": "Async High-Throughput Core",
        "std_1_desc": "Python 3.12, Aiogram 3.x, and async SQLAlchemy/PostgreSQL handle thousands of concurrent requests.",
        "std_2_title": "Payment & Idempotency Safety",
        "std_2_desc": "Click.uz, Payme.uz, Telegram Stars (XTR), and atomic balance ledgers prevent duplicate charges.",
        "std_3_title": "Anti-Ban & Smart Scheduler",
        "std_3_desc": "Telethon MTProto sessions, randomized jitter intervals, and adaptive FloodWait backoff.",
        "std_4_title": "24/7 Cloud Deploy & Testing",
        "std_4_desc": "Docker, Railway, Linux Systemd, automated backups, and comprehensive Pytest coverage.",
        "calc_eyebrow": "INTERACTIVE CALCULATOR",
        "calc_title": "Estimate Your Custom Bot",
        "calc_subtitle": (
            "Pick your bot category and PRO modules — get an instant budget and "
            "delivery timeline estimate."
        ),
        "calc_type_label": "1. Select Bot Category",
        "calc_modules_label": "2. Additional PRO Modules",
        "calc_speed_label": "3. Delivery Speed",
        "calc_speed_std": "Standard (5–10 days)",
        "calc_speed_exp": "Express (2–4 days, +30%)",
        "calc_est_budget": "Estimated Investment",
        "calc_est_days": "Estimated Timeline",
        "calc_days_unit": "days",
        "calc_btn_apply": "Request Quote with This Config",
        "order_eyebrow": "START A PROJECT",
        "order_title": "Order a Custom Telegram Bot",
        "order_subtitle": (
            "Submit your project brief — it is stored in our CRM and generates a "
            "pre-filled Telegram link for instant discussion."
        ),
        "field_name": "Your Name",
        "field_tg": "Telegram @username",
        "field_phone": "Phone Number (optional)",
        "field_type": "Bot Type",
        "field_budget": "Estimated Budget",
        "field_desc": "Project details (key features & workflow)",
        "btn_submit_order": "Submit Order Request",
        "order_success_title": "Order Request Received!",
        "order_success_desc": "Tracking Code:",
        "order_tg_btn": "Send via Telegram",
        "detail_back": "Back to Catalog",
        "detail_features": "Core Capabilities",
        "detail_architecture": "System Architecture & Security",
        "detail_stack": "Technology Stack",
        "detail_faq": "Frequently Asked Questions",
        "detail_order_similar": "Order a Similar Bot",
        "arch_uptime": "Uptime Target",
        "arch_latency": "Avg Latency",
        "arch_deploy": "Deployment",
        "arch_integrations": "Integrations",
        "arch_security": "Security Posture",
        "footer_rights": "All rights reserved.",
        "footer_tagline": "World-standard Telegram bots and automation engineering.",
        "status_active": "Active (Live)",
        "status_beta": "Beta",
        "status_maintenance": "Maintenance",
    },
}


def get_lang(lang: str | None) -> str:
    """Normalize language code to uz/ru/en."""
    if lang and lang.lower() in SUPPORTED_LANGS:
        return lang.lower()
    return "uz"


def get_translations(lang: str | None) -> dict[str, Any]:
    """Return UI translation dictionary for the given language."""
    return TRANSLATIONS[get_lang(lang)]
