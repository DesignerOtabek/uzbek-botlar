"""Initial data seeding for Uzbek Botlar."""

from __future__ import annotations

import os

from auth import hash_password
from database import create_bot, get_bot_by_slug, get_setting, list_bots, set_setting, update_bot


def ensure_seeded() -> None:
    """Seed default settings and flagship bots if database is empty."""
    defaults = {
        "brand_name": "Uzbek Botlar",
        "owner_telegram": "@otabek_boy",
        "owner_telegram_url": "https://t.me/otabek_boy",
        "support_channel": "https://t.me/otabek_boy",
        "admin_username": os.environ.get("ADMIN_USERNAME", "admin"),
        "hero_uptime": "99.9%",
        "hero_response": "< 120ms",
    }
    for key, val in defaults.items():
        if not get_setting(key):
            set_setting(key, val)

    if not get_setting("admin_password_hash"):
        initial_pw = os.environ.get("ADMIN_PASSWORD", "uzbekbotlar2026")
        set_setting("admin_password_hash", hash_password(initial_pw))

    existing_bots = list_bots(published_only=False)
    if existing_bots:
        default_images = {
            "smm-boy-bot": "/static/uploads/smm_boy_bot.jpg",
            "avto-xabar-pro": "/static/uploads/avto_xabar_pro.jpg",
        }
        for slug, img_url in default_images.items():
            bot = get_bot_by_slug(slug, published_only=False)
            if bot and not bot.get("image_url"):
                update_bot(bot["id"], {"image_url": img_url})
        return

    create_bot(
        {
            "slug": "smm-boy-bot",
            "name": "SMM Boy Bot",
            "telegram_username": "@smm_boy_app",
            "telegram_url": "https://t.me/smm_boy_app",
            "category": "marketplace",
            "status": "active",
            "is_featured": True,
            "is_published": True,
            "sort_order": 1,
            "accent_color": "#0EA5E9",
            "icon_emoji": "⚡",
            "image_url": "/static/uploads/smm_boy_bot.jpg",
            "badge_text": "FLAGSHIP PRO",
            "price_label_uz": "24/7 Avto-Xizmat",
            "price_label_ru": "24/7 Авто-Сервис",
            "price_label_en": "24/7 Auto-Service",
            "tagline_uz": (
                "13 ta bo'limli futuristik Telegram Marketplace: Stars, NFT, Gifts, "
                "Usernames, SMM, o'yin valyutalari va 5 ta to'lov tizimi."
            ),
            "tagline_ru": (
                "Футуристичный Telegram-маркетплейс с 13 разделами: Stars, NFT, Gifts, "
                "Usernames, SMM, игровые валюты и 5 платежных систем."
            ),
            "tagline_en": (
                "Futuristic 13-module Telegram Marketplace: Stars, NFT, Gifts, "
                "Usernames, SMM services, gaming top-ups & 5 payment gateways."
            ),
            "description_uz": (
                "SMM Boy Bot — bu Python 3.12+, Aiogram 3.x, SQLAlchemy 2.0 (async) va "
                "PostgreSQL/SQLite asosida qurilgan professional raqamli xizmatlar "
                "marketplace tizimi. Rasmiy Telegram Stars (XTR), Click.uz, Payme.uz "
                "webhooklari, atomar balans ledgeri, anti-fraud referal tizimi va "
                "kuchli /admin boshqaruv paneli bilan jihozlangan."
            ),
            "description_ru": (
                "SMM Boy Bot — профессиональный маркетплейс цифровых услуг на базе "
                "Python 3.12+, Aiogram 3.x, SQLAlchemy 2.0 (async) и PostgreSQL/SQLite. "
                "Поддерживает официальные Telegram Stars (XTR), вебхуки Click.uz и Payme.uz, "
                "атомарный леджер баланса, антифрод-рефералку и мощную админ-панель."
            ),
            "description_en": (
                "SMM Boy Bot is an enterprise-grade digital services marketplace built on "
                "Python 3.12+, Aiogram 3.x, async SQLAlchemy 2.0, and PostgreSQL/SQLite. "
                "Features official Telegram Stars (XTR), Click.uz & Payme.uz webhooks, "
                "atomic balance ledgering, anti-fraud referrals, and a full admin suite."
            ),
            "features": [
                {
                    "icon": "⭐",
                    "title_uz": "Telegram Stars, NFT, Gifts & Usernames",
                    "title_ru": "Telegram Stars, NFT, Gifts и Usernames",
                    "title_en": "Telegram Stars, NFT, Gifts & Usernames",
                    "desc_uz": "Rasmiy Telegram ekotizimi mahsulotlari, Fragment sinxronizatsiyasi va tezkor yetkazib berish.",
                    "desc_ru": "Продукты экосистемы Telegram, синхронизация с Fragment и быстрая выдача.",
                    "desc_en": "Official Telegram ecosystem assets with Fragment sync and instant fulfillment.",
                },
                {
                    "icon": "💳",
                    "title_uz": "5 ta To'lov Tizimi Arxitekturasi",
                    "title_ru": "5 платежных систем",
                    "title_en": "5-Gateway Payment Architecture",
                    "desc_uz": "Telegram Stars (XTR), Click.uz (MD5), Payme.uz (JSON-RPC), Karta cheki va Ichki atomar balans.",
                    "desc_ru": "Telegram Stars (XTR), Click.uz (MD5), Payme.uz (JSON-RPC), ручная оплата и внутренний баланс.",
                    "desc_en": "Telegram Stars (XTR), Click.uz (MD5), Payme.uz (JSON-RPC), card receipt review & atomic ledger.",
                },
                {
                    "icon": "📱",
                    "title_uz": "SMM, O'yinlar & Raqamli Obunalar",
                    "title_ru": "SMM, Игры и Цифровые подписки",
                    "title_en": "SMM, Gaming & Digital Subscriptions",
                    "desc_uz": "Telegram/Instagram SMM, PUBG UC, MLBB Diamonds, Telegram Premium, ChatGPT Plus va Canva Pro.",
                    "desc_ru": "SMM для Telegram/Instagram, PUBG UC, MLBB Diamonds, Telegram Premium, ChatGPT Plus и Canva Pro.",
                    "desc_en": "Telegram/Instagram SMM, PUBG UC, MLBB Diamonds, Telegram Premium, ChatGPT Plus & Canva Pro.",
                },
                {
                    "icon": "🛡️",
                    "title_uz": "Idempotency & Anti-Fraud Himoyasi",
                    "title_ru": "Idempotency и Антифрод защита",
                    "title_en": "Idempotency & Anti-Fraud Protection",
                    "desc_uz": "Takroriy buyurtma va soxta tranzaksiyalardan to'liq himoya; telefon raqam so'ralmaydi.",
                    "desc_ru": "Защита от дублей заказов и фейковых транзакций; номер телефона не требуется.",
                    "desc_en": "Protected against duplicate orders and spoofed payments with zero phone-number friction.",
                },
            ],
            "tech_stack": [
                "Python 3.12+",
                "Aiogram 3.x",
                "SQLAlchemy 2.0",
                "FastAPI Webhooks",
                "PostgreSQL / SQLite",
                "Alembic",
                "Pytest",
            ],
            "architecture": {
                "uptime": "99.95%",
                "response_time": "~85ms",
                "deployment": "Docker / Railway / VPS Systemd",
                "integrations": "Click.uz, Payme.uz, Telegram Stars XTR, Fragment, SMM API",
                "security_notes_uz": "Tasdiqlanmagan to'lovlar hech qachon balansga yozilmaydi; atomar tranzaksiya ledgeri va anti-spam throttling.",
                "security_notes_ru": "Неподтвержденные платежи никогда не зачисляются; атомарный леджер и anti-spam throttling.",
                "security_notes_en": "Unverified payments never settle; atomic balance ledger with idempotency keys and anti-spam throttling.",
            },
            "metrics": [
                {
                    "value": "13+",
                    "label_uz": "Asosiy bo'limlar",
                    "label_ru": "Основных разделов",
                    "label_en": "Core modules",
                },
                {
                    "value": "5",
                    "label_uz": "To'lov usullari",
                    "label_ru": "Способов оплаты",
                    "label_en": "Payment methods",
                },
                {
                    "value": "24/7",
                    "label_uz": "Avtomatik ijro",
                    "label_ru": "Авто-обработка",
                    "label_en": "Auto fulfillment",
                },
            ],
            "faq": [
                {
                    "q_uz": "To'lovlar qanday qabul qilinadi?",
                    "q_ru": "Как принимаются платежи?",
                    "q_en": "Which payment methods are supported?",
                    "a_uz": "Click.uz, Payme.uz, Telegram Stars (XTR), karta orqali chek tekshiruvi va ichki balans orqali to'liq avtomatik yoki admin tasdig'i bilan ishlaydi.",
                    "a_ru": "Поддерживаются Click.uz, Payme.uz, Telegram Stars (XTR), оплата по чеку на карту и внутренний баланс.",
                    "a_en": "Supports Click.uz, Payme.uz, Telegram Stars (XTR), card receipt verification, and internal wallet balance.",
                },
                {
                    "q_uz": "Ro'yxatdan o'tish uchun telefon raqam kerakmi?",
                    "q_ru": "Нужен ли номер телефона для входа?",
                    "q_en": "Is a phone number required?",
                    "a_uz": "Yo'q, foydalanuvchi profili faqat Telegram ID va Username asosida xavfsiz ishlaydi.",
                    "a_ru": "Нет, профиль работает только на базе Telegram ID и Username.",
                    "a_en": "No, profiles operate strictly via Telegram ID and Username for maximum privacy.",
                },
            ],
        }
    )

    create_bot(
        {
            "slug": "avto-xabar-pro",
            "name": "Avto-Xabar PRO",
            "telegram_username": "@Avto_xabar_app",
            "telegram_url": "https://t.me/Avto_xabar_app",
            "category": "automation",
            "status": "active",
            "is_featured": True,
            "is_published": True,
            "sort_order": 2,
            "accent_color": "#10B981",
            "icon_emoji": "📡",
            "image_url": "/static/uploads/avto_xabar_pro.jpg",
            "badge_text": "MULTI-ACCOUNT",
            "price_label_uz": "PRO Obuna",
            "price_label_ru": "PRO Подписка",
            "price_label_en": "PRO Subscription",
            "tagline_uz": (
                "Telegram akkauntlarni bot ichidan xavfsiz ulab, guruhlarga Spintax va "
                "Anti-Ban himoyasi bilan avtomatik xabar tarqatuvchi PRO tizim."
            ),
            "tagline_ru": (
                "PRO-система мультиаккаунтной авто-рассылки по группам Telegram со "
                "Spintax, медиа-шаблонами и защитой Anti-Ban."
            ),
            "tagline_en": (
                "Multi-account Telegram auto-broadcasting system with in-bot secure "
                "Numpad login, Spintax templates, and smart Anti-Ban scheduling."
            ),
            "description_uz": (
                "Avto-Xabar PRO — bir nechta Telegram akkauntlarni to'g'ridan-to'g'ri bot "
                "ichidagi xavfsiz ekran Numpad klaviaturasi orqali ulab, tanlangan guruh va "
                "chatlarga reja asosida xabar yuboruvchi yuqori barqarorlikdagi tizim. "
                "Spintax, dinamik teglar, Forward rejimi va FloodWait/SlowMode moslashuviga ega."
            ),
            "description_ru": (
                "Avto-Xabar PRO — отказоустойчивая система для подключения нескольких "
                "Telegram-аккаунтов через встроенную защищенную Numpad-клавиатуру и "
                "плановой рассылки по группам. Поддерживает Spintax, динамические теги и Anti-Ban."
            ),
            "description_en": (
                "Avto-Xabar PRO connects multiple Telegram accounts via an in-bot secure "
                "Numpad keypad (preventing login code expiration) and runs smart scheduled "
                "group broadcasts with Spintax, dynamic tags, and adaptive FloodWait protection."
            ),
            "features": [
                {
                    "icon": "🔐",
                    "title_uz": "Bot ichida Xavfsiz Akkaunt Ulash (Numpad)",
                    "title_ru": "Безопасное подключение через Numpad",
                    "title_en": "Secure In-Bot Numpad Account Linking",
                    "desc_uz": "Raqam + Numpad kod (kod kuyib qolmaydi), 2FA parol, StringSession va @SpamBot tekshiruvi.",
                    "desc_ru": "Номер + Numpad код, 2FA, StringSession и мгновенная проверка через @SpamBot.",
                    "desc_en": "Phone + Numpad entry, 2FA password, StringSession import, and 1-tap @SpamBot status check.",
                },
                {
                    "icon": "🧬",
                    "title_uz": "Spintax, Media & Forward Rejimi",
                    "title_ru": "Spintax, Медиа и Forward режим",
                    "title_en": "Spintax, Rich Media & Forward Mode",
                    "desc_uz": "Matn, rasm, video, GIF, voice, video_note, t.me post forward va {group_name}/{time}/{date} teglari.",
                    "desc_ru": "Текст, фото, видео, GIF, voice, кружки, forward постов и теги {group_name}/{time}/{date}.",
                    "desc_en": "Text, photo, video, GIF, voice, video notes, post forwarding & dynamic tags.",
                },
                {
                    "icon": "🛡️",
                    "title_uz": "Anti-Ban & Aqlli Rejalashtiruvchi",
                    "title_ru": "Anti-Ban и Умный Планировщик",
                    "title_en": "Anti-Ban & Smart Scheduler",
                    "desc_uz": "Tasodifiy pauza (jitter), Toshkent vaqti ish oynasi, SlowModeWait va FloodWait moslashuvi.",
                    "desc_ru": "Случайные паузы (jitter), рабочее окно по Ташкенту, обработка SlowModeWait и FloodWait.",
                    "desc_en": "Randomized inter-group jitter, Tashkent time windows, and automatic FloodWait/SlowMode backoff.",
                },
                {
                    "icon": "📋",
                    "title_uz": "Guruhlarni Avto-Skanerlash va Boshqarish",
                    "title_ru": "Авто-скан и управление группами",
                    "title_en": "Auto-Scan & Group Management",
                    "desc_uz": "Akkauntdagi barcha guruhlarni yuklash, sahifalangan ro'yxat va @username orqali tezkor qo'shilish.",
                    "desc_ru": "Автозагрузка всех групп аккаунта, удобная пагинация и вступление по @username.",
                    "desc_en": "Automatic group discovery, paginated toggle controls, and instant join by invite link or @username.",
                },
            ],
            "tech_stack": [
                "Python 3.12",
                "Aiogram 3.x",
                "Telethon",
                "SQLite WAL",
                "Docker",
                "i18n (UZ/RU/EN)",
            ],
            "architecture": {
                "uptime": "99.9%",
                "response_time": "~110ms",
                "deployment": "Docker / Railway / Windows & Linux VPS",
                "integrations": "Telegram MTProto (Telethon), Bot API (Aiogram 3), @SpamBot",
                "security_notes_uz": "Numpad kod kiritish tizimi Telegram kodining chatda ko'rinib kuyishini oldini oladi; 2FA va yopiq/ochiq rejim mavjud.",
                "security_notes_ru": "Ввод кода через Numpad защищает сессию от сгорания кода; поддержка 2FA и приватного режима.",
                "security_notes_en": "In-bot Numpad prevents Telegram login code invalidation; supports 2FA and public/private access policies.",
            },
            "metrics": [
                {
                    "value": "Multi",
                    "label_uz": "Akkauntlar soni",
                    "label_ru": "Мультиаккаунт",
                    "label_en": "Multi-Account",
                },
                {
                    "value": "7 xil",
                    "label_uz": "Media formatlar",
                    "label_ru": "Медиа форматов",
                    "label_en": "Media formats",
                },
                {
                    "value": "Anti-Ban",
                    "label_uz": "FloodWait himoya",
                    "label_ru": "Защита FloodWait",
                    "label_en": "Adaptive backoff",
                },
            ],
            "faq": [
                {
                    "q_uz": "Telegram akkaunt bloklanib qolmaydimi?",
                    "q_ru": "Не заблокируют ли Telegram-аккаунт?",
                    "q_en": "How does it protect Telegram accounts from bans?",
                    "a_uz": "Tizim Spintax matn o'zgarishi, guruhlar orasida tasodifiy pauza (jitter), ish vaqti oynasi va FloodWaitError ga avtomatik kutish bilan xavfni minimallashtiradi.",
                    "a_ru": "Система использует Spintax, случайные паузы между группами, рабочее время и автоматическую обработку FloodWaitError.",
                    "a_en": "Uses Spintax variation, randomized inter-message jitter, scheduled work hours, and automatic FloodWait backoff.",
                },
                {
                    "q_uz": "Qanday formatdagi xabarlarni yuborish mumkin?",
                    "q_ru": "Какие форматы сообщений поддерживаются?",
                    "q_en": "What message formats are supported?",
                    "a_uz": "Matn, rasm, video, GIF, fayl, ovozli xabar (voice), dumaloq video (video_note) va kanal/guruh postidan to'g'ridan-to'g'ri forward.",
                    "a_ru": "Текст, фото, видео, GIF, документы, голосовые, видеосообщения и forward постов по ссылке.",
                    "a_en": "Text, images, videos, GIFs, documents, voice messages, video notes, and direct post forwarding.",
                },
            ],
        }
    )
