"""Uzbek Botlar — World-standard Telegram Bots Platform & Admin CRM."""

from __future__ import annotations

import re
import secrets
import sqlite3
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Any
from urllib.parse import quote

from fastapi import Depends, FastAPI, File, Form, HTTPException, Query, Request, UploadFile, status
from fastapi.responses import FileResponse, HTMLResponse, JSONResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel, Field

from auth import (
    SESSION_COOKIE_NAME,
    create_session_token,
    hash_password,
    verify_password,
    verify_session_token,
)
from database import (
    create_bot,
    create_order,
    delete_bot,
    delete_order,
    get_bot_by_id,
    get_bot_by_slug,
    get_setting,
    get_settings,
    get_uploads_dir,
    init_db,
    list_bots,
    list_orders,
    set_setting,
    set_settings_bulk,
    toggle_bot_flag,
    update_bot,
    update_order,
)
from i18n import SUPPORTED_LANGS, get_lang, get_translations
from seed import ensure_seeded

BASE_DIR = Path(__file__).resolve().parent
TEMPLATES = Jinja2Templates(directory=str(BASE_DIR / "templates"))

VALID_CATEGORIES = {
    "marketplace",
    "automation",
    "ai",
    "media",
    "fintech",
    "custom",
}
VALID_STATUSES = {"active", "beta", "maintenance", "archived"}
VALID_ORDER_STATUSES = {"new", "in_progress", "completed", "cancelled"}


@asynccontextmanager
async def lifespan(_: FastAPI):
    """Initialize SQLite schema and seed initial data on startup."""
    init_db()
    ensure_seeded()
    yield


app = FastAPI(
    title="Uzbek Botlar Platform",
    version="1.0.0",
    lifespan=lifespan,
)

STATIC_DIR = BASE_DIR / "static"
STATIC_DIR.mkdir(parents=True, exist_ok=True)
app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")


def _slugify(value: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", value.strip().lower()).strip("-")
    return slug or f"bot-{secrets.token_hex(3)}"


def _normalize_tg_username(username: str) -> str:
    cleaned = username.strip()
    if cleaned.startswith("https://t.me/"):
        cleaned = cleaned.removeprefix("https://t.me/").split("/")[0].split("?")[0]
    elif cleaned.startswith("http://t.me/"):
        cleaned = cleaned.removeprefix("http://t.me/").split("/")[0].split("?")[0]
    elif cleaned.startswith("t.me/"):
        cleaned = cleaned.removeprefix("t.me/").split("/")[0].split("?")[0]
    cleaned = cleaned.lstrip("@").strip()
    return f"@{cleaned}" if cleaned else "@otabek_boy"


def _normalize_tg_url(url: str, username: str) -> str:
    cleaned = url.strip()
    if cleaned:
        if cleaned.startswith("@"):
            return f"https://t.me/{cleaned.lstrip('@')}"
        if cleaned.startswith("t.me/"):
            return f"https://{cleaned}"
        if cleaned.startswith(("http://", "https://")):
            return cleaned
    handle = username.lstrip("@")
    return f"https://t.me/{handle}" if handle else "https://t.me/otabek_boy"


def _pick_lang_field(obj: dict[str, Any], base: str, lang: str) -> str:
    for candidate in (lang, "uz", "en", "ru"):
        val = obj.get(f"{base}_{candidate}")
        if isinstance(val, str) and val.strip():
            return val.strip()
    return ""


def localize_bot(bot: dict[str, Any], lang: str) -> dict[str, Any]:
    """Return a view-friendly localized representation of a bot."""
    localized = dict(bot)
    localized["tagline"] = _pick_lang_field(bot, "tagline", lang)
    localized["description"] = _pick_lang_field(bot, "description", lang)
    localized["price_label"] = _pick_lang_field(bot, "price_label", lang)

    loc_features = []
    for feat in bot.get("features", []):
        loc_features.append(
            {
                "icon": feat.get("icon", "✨"),
                "title": _pick_lang_field(feat, "title", lang),
                "desc": _pick_lang_field(feat, "desc", lang),
            }
        )
    localized["features_localized"] = loc_features

    loc_metrics = []
    for m in bot.get("metrics", []):
        loc_metrics.append(
            {
                "value": m.get("value", ""),
                "label": _pick_lang_field(m, "label", lang),
            }
        )
    localized["metrics_localized"] = loc_metrics

    loc_faq = []
    for item in bot.get("faq", []):
        loc_faq.append(
            {
                "q": _pick_lang_field(item, "q", lang),
                "a": _pick_lang_field(item, "a", lang),
            }
        )
    localized["faq_localized"] = loc_faq

    arch = dict(bot.get("architecture", {}))
    arch["security_notes"] = _pick_lang_field(arch, "security_notes", lang)
    localized["architecture_localized"] = arch
    return localized


def _resolve_lang(request: Request, lang_param: str | None = None) -> str:
    if lang_param and lang_param.lower() in SUPPORTED_LANGS:
        return lang_param.lower()
    cookie_lang = request.cookies.get("ub_lang")
    return get_lang(cookie_lang)


def _get_current_admin(request: Request) -> dict[str, Any] | None:
    token = request.cookies.get(SESSION_COOKIE_NAME)
    return verify_session_token(token)


def require_admin_api(request: Request) -> dict[str, Any]:
    """Dependency enforcing authenticated admin session on API endpoints."""
    admin = _get_current_admin(request)
    if not admin:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Admin authentication required",
        )
    return admin


class BotPayload(BaseModel):
    """Payload for creating or updating a bot in the Admin Panel."""

    name: str = Field(..., min_length=2, max_length=100)
    slug: str | None = None
    telegram_username: str = Field(..., min_length=2, max_length=80)
    telegram_url: str = Field(default="", max_length=255)
    category: str = Field(default="automation")
    status: str = Field(default="active")
    is_featured: bool = False
    is_published: bool = True
    sort_order: int = Field(default=100, ge=0, le=9999)
    accent_color: str = Field(default="#0EA5E9", max_length=20)
    icon_emoji: str = Field(default="🤖", max_length=16)
    image_url: str = Field(default="", max_length=300)
    badge_text: str = Field(default="PRO", max_length=30)
    price_label_uz: str = Field(default="Kelishilgan", max_length=80)
    price_label_ru: str = Field(default="", max_length=80)
    price_label_en: str = Field(default="", max_length=80)
    tagline_uz: str = Field(..., min_length=4, max_length=300)
    tagline_ru: str = Field(default="", max_length=300)
    tagline_en: str = Field(default="", max_length=300)
    description_uz: str = Field(default="", max_length=4000)
    description_ru: str = Field(default="", max_length=4000)
    description_en: str = Field(default="", max_length=4000)
    features: list[dict[str, Any]] = Field(default_factory=list)
    tech_stack: list[str] = Field(default_factory=list)
    architecture: dict[str, Any] = Field(default_factory=dict)
    metrics: list[dict[str, Any]] = Field(default_factory=list)
    faq: list[dict[str, Any]] = Field(default_factory=list)


def _normalize_bot_payload(payload: BotPayload) -> dict[str, Any]:
    data = payload.model_dump()
    data["slug"] = _slugify(data["slug"] or data["name"])
    data["telegram_username"] = _normalize_tg_username(data["telegram_username"])
    data["telegram_url"] = _normalize_tg_url(
        data["telegram_url"], data["telegram_username"]
    )
    if data["category"] not in VALID_CATEGORIES:
        data["category"] = "custom"
    if data["status"] not in VALID_STATUSES:
        data["status"] = "active"
    if not re.match(r"^#[0-9a-fA-F]{3,8}$", data["accent_color"].strip()):
        data["accent_color"] = "#0EA5E9"
    # Smart fallbacks so single-language admin entry renders cleanly in all 3 languages
    for base in ("price_label", "tagline", "description"):
        uz_val = (data.get(f"{base}_uz") or "").strip()
        if not data.get(f"{base}_ru", "").strip():
            data[f"{base}_ru"] = uz_val
        if not data.get(f"{base}_en", "").strip():
            data[f"{base}_en"] = uz_val
    if not data["description_uz"].strip():
        data["description_uz"] = data["tagline_uz"]
        data["description_ru"] = data["tagline_ru"]
        data["description_en"] = data["tagline_en"]
    return data


class OrderPayload(BaseModel):
    """Public custom bot order inquiry payload."""

    client_name: str = Field(..., min_length=2, max_length=100)
    client_telegram: str = Field(..., min_length=2, max_length=80)
    client_phone: str = Field(default="", max_length=40)
    bot_type: str = Field(..., min_length=2, max_length=100)
    budget_estimate: str = Field(default="", max_length=100)
    selected_modules: list[str] = Field(default_factory=list)
    timeline: str = Field(default="standard", max_length=40)
    description: str = Field(default="", max_length=2000)
    language: str = Field(default="uz", max_length=10)


class OrderUpdatePayload(BaseModel):
    """Admin payload for updating order status and notes."""

    status: str
    admin_notes: str = Field(default="", max_length=2000)


class SettingsPayload(BaseModel):
    """Admin payload for updating public brand/contact settings."""

    brand_name: str = Field(..., min_length=2, max_length=80)
    owner_telegram: str = Field(..., min_length=2, max_length=80)
    support_channel: str = Field(default="", max_length=200)
    hero_uptime: str = Field(default="99.9%", max_length=30)
    hero_response: str = Field(default="< 120ms", max_length=30)


class ChangePasswordPayload(BaseModel):
    """Admin payload for updating admin password."""

    current_password: str = Field(..., min_length=4)
    new_password: str = Field(..., min_length=6, max_length=128)


@app.get("/health")
def health_check() -> dict[str, str]:
    """Health check endpoint for Docker/Railway monitoring."""
    return {"status": "ok", "service": "uzbek_botlar"}


@app.get("/", response_class=HTMLResponse)
def home_page(request: Request, lang: str | None = Query(default=None)):
    """Render the main Uzbek Botlar landing page & catalog."""
    active_lang = _resolve_lang(request, lang)
    t = get_translations(active_lang)
    settings = get_settings()
    bots = [localize_bot(b, active_lang) for b in list_bots(published_only=True)]

    response = TEMPLATES.TemplateResponse(
        request,
        "index.html",
        {
            "lang": active_lang,
            "t": t,
            "settings": settings,
            "bots": bots,
            "bots_count": len(bots),
            "is_admin": _get_current_admin(request) is not None,
        },
    )
    if lang and lang.lower() in SUPPORTED_LANGS:
        response.set_cookie("ub_lang", active_lang, max_age=60 * 60 * 24 * 90)
    return response


@app.get("/bots/{slug}", response_class=HTMLResponse)
def bot_detail_page(
    request: Request, slug: str, lang: str | None = Query(default=None)
):
    """Render dedicated PRO detail page for a specific bot."""
    active_lang = _resolve_lang(request, lang)
    t = get_translations(active_lang)
    settings = get_settings()
    bot = get_bot_by_slug(slug, published_only=True)
    if not bot:
        raise HTTPException(status_code=404, detail="Bot not found")
    localized = localize_bot(bot, active_lang)
    other_bots = [
        localize_bot(b, active_lang)
        for b in list_bots(published_only=True)
        if b["slug"] != slug
    ][:3]

    response = TEMPLATES.TemplateResponse(
        request,
        "bot_detail.html",
        {
            "lang": active_lang,
            "t": t,
            "settings": settings,
            "bot": localized,
            "other_bots": other_bots,
            "is_admin": _get_current_admin(request) is not None,
        },
    )
    if lang and lang.lower() in SUPPORTED_LANGS:
        response.set_cookie("ub_lang", active_lang, max_age=60 * 60 * 24 * 90)
    return response


@app.get("/api/bots")
def api_list_bots(
    category: str | None = None,
    q: str | None = None,
    featured: bool = False,
    lang: str = "uz",
) -> dict[str, Any]:
    """Public JSON endpoint for searching and filtering published bots."""
    active_lang = get_lang(lang)
    bots = [
        localize_bot(b, active_lang)
        for b in list_bots(
            published_only=True, category=category, query=q, featured_only=featured
        )
    ]
    return {"items": bots, "total": len(bots)}


@app.get("/api/bots/{slug}")
def api_get_bot(slug: str, lang: str = "uz") -> dict[str, Any]:
    """Public JSON endpoint returning full PRO specs of a bot."""
    bot = get_bot_by_slug(slug, published_only=True)
    if not bot:
        raise HTTPException(status_code=404, detail="Bot topilmadi")
    return localize_bot(bot, get_lang(lang))


@app.post("/api/orders", status_code=status.HTTP_201_CREATED)
def api_create_order(payload: OrderPayload) -> dict[str, Any]:
    """Persist a custom bot order and generate a direct Telegram link."""
    tracking_code = f"UB-2026-{secrets.randbelow(9000) + 1000}"
    tg_handle = _normalize_tg_username(payload.client_telegram)
    order = create_order(
        {
            "tracking_code": tracking_code,
            "client_name": payload.client_name.strip(),
            "client_telegram": tg_handle,
            "client_phone": payload.client_phone.strip(),
            "bot_type": payload.bot_type.strip(),
            "budget_estimate": payload.budget_estimate.strip(),
            "selected_modules": payload.selected_modules,
            "timeline": payload.timeline.strip(),
            "description": payload.description.strip(),
            "language": get_lang(payload.language),
        }
    )

    owner_tg = get_setting("owner_telegram", "@otabek_boy").lstrip("@")
    modules_str = ", ".join(payload.selected_modules) if payload.selected_modules else "-"
    msg_text = (
        f"Assalomu alaykum! Uzbek Botlar saytidan yangi buyurtma ({tracking_code}):\n"
        f"• Ism: {order['client_name']}\n"
        f"• Telegram: {order['client_telegram']}\n"
        f"• Yo'nalish: {order['bot_type']}\n"
        f"• Modullar: {modules_str}\n"
        f"• Byudjet: {order['budget_estimate'] or 'Kelishilgan'}\n"
        f"• Muddat: {order['timeline']}\n"
        f"• Tavsif: {order['description'] or '-'}"
    )
    tg_link = f"https://t.me/{owner_tg}?text={quote(msg_text)}"
    return {"order": order, "telegram_link": tg_link}


# ---------------- ADMIN ROUTES ----------------


@app.get("/admin/login", response_class=HTMLResponse)
def admin_login_page(request: Request, error: str | None = None):
    """Render Admin Panel login page."""
    if _get_current_admin(request):
        return RedirectResponse(url="/admin", status_code=status.HTTP_302_FOUND)
    settings = get_settings()
    return TEMPLATES.TemplateResponse(
        request,
        "admin_login.html",
        {"settings": settings, "error": error},
    )


@app.post("/admin/login")
def admin_login_submit(
    request: Request,
    username: str = Form(...),
    password: str = Form(...),
):
    """Verify admin credentials and set signed HTTP-only cookie."""
    expected_user = get_setting("admin_username", "admin")
    stored_hash = get_setting("admin_password_hash", "")
    if username.strip() != expected_user or not verify_password(password, stored_hash):
        settings = get_settings()
        return TEMPLATES.TemplateResponse(
            request,
            "admin_login.html",
            {
                "settings": settings,
                "error": "Login yoki parol noto'g'ri!",
            },
            status_code=status.HTTP_401_UNAUTHORIZED,
        )
    token = create_session_token(expected_user)
    response = RedirectResponse(url="/admin", status_code=status.HTTP_302_FOUND)
    response.set_cookie(
        SESSION_COOKIE_NAME,
        token,
        httponly=True,
        samesite="lax",
        max_age=60 * 60 * 24 * 7,
    )
    return response


@app.post("/admin/logout")
def admin_logout() -> RedirectResponse:
    """Clear admin session cookie."""
    response = RedirectResponse(url="/admin/login", status_code=status.HTTP_302_FOUND)
    response.delete_cookie(SESSION_COOKIE_NAME)
    return response


@app.get("/admin", response_class=HTMLResponse)
def admin_dashboard_page(request: Request):
    """Render protected Admin Panel dashboard."""
    admin = _get_current_admin(request)
    if not admin:
        return RedirectResponse(url="/admin/login", status_code=status.HTTP_302_FOUND)
    settings = get_settings()
    bots = list_bots(published_only=False)
    orders = list_orders()
    return TEMPLATES.TemplateResponse(
        request,
        "admin.html",
        {
            "admin": admin,
            "settings": settings,
            "bots": bots,
            "orders": orders,
        },
    )


@app.get("/uploads/{filename}")
def serve_uploaded_image(filename: str):
    """Serve admin-uploaded bot images from the persistent data/uploads directory."""
    safe_name = Path(filename).name
    file_path = get_uploads_dir() / safe_name
    if not file_path.is_file():
        raise HTTPException(status_code=404, detail="Image not found")
    return FileResponse(file_path)


@app.post("/api/admin/upload-image")
async def api_admin_upload_image(
    file: UploadFile = File(...),
    _: dict[str, Any] = Depends(require_admin_api),
) -> dict[str, str]:
    """Upload a bot avatar image to the persistent uploads directory safely."""
    ext = Path(file.filename or "").suffix.lower()
    if ext not in {".png", ".jpg", ".jpeg", ".webp", ".gif"}:
        raise HTTPException(
            status_code=400,
            detail="Faqat PNG, JPG, WEBP yoki GIF rasm yuklash mumkin.",
        )
    content = await file.read()
    if len(content) > 5 * 1024 * 1024:
        raise HTTPException(status_code=400, detail="Rasm hajmi 5MB dan oshmasligi kerak.")
    uploads_dir = get_uploads_dir()
    filename = f"bot_{secrets.token_hex(8)}{ext}"
    (uploads_dir / filename).write_bytes(content)
    return {"image_url": f"/uploads/{filename}"}


@app.get("/api/admin/bots")
def api_admin_list_bots(_: dict[str, Any] = Depends(require_admin_api)) -> dict[str, Any]:
    """List all bots (including unpublished/archived) for Admin Panel."""
    bots = list_bots(published_only=False)
    return {"items": bots, "total": len(bots)}


@app.post("/api/admin/bots", status_code=status.HTTP_201_CREATED)
def api_admin_create_bot(
    payload: BotPayload, _: dict[str, Any] = Depends(require_admin_api)
) -> dict[str, Any]:
    """Create a new bot from Admin Panel."""
    data = _normalize_bot_payload(payload)
    try:
        bot = create_bot(data)
    except sqlite3.IntegrityError:
        data["slug"] = f"{data['slug']}-{secrets.token_hex(2)}"
        bot = create_bot(data)
    return {"bot": bot}


@app.put("/api/admin/bots/{bot_id}")
def api_admin_update_bot(
    bot_id: int,
    payload: BotPayload,
    _: dict[str, Any] = Depends(require_admin_api),
) -> dict[str, Any]:
    """Update an existing bot from Admin Panel."""
    data = _normalize_bot_payload(payload)
    try:
        updated = update_bot(bot_id, data)
    except sqlite3.IntegrityError as exc:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Bu slug allaqachon boshqa botda band qilingan.",
        ) from exc
    if not updated:
        raise HTTPException(status_code=404, detail="Bot topilmadi")
    return {"bot": updated}


@app.patch("/api/admin/bots/{bot_id}/toggle")
def api_admin_toggle_bot(
    bot_id: int,
    field: str = Query(..., pattern="^(is_published|is_featured)$"),
    _: dict[str, Any] = Depends(require_admin_api),
) -> dict[str, Any]:
    """Toggle publication or featured state of a bot."""
    updated = toggle_bot_flag(bot_id, field)
    if not updated:
        raise HTTPException(status_code=404, detail="Bot topilmadi")
    return {"bot": updated}


@app.delete("/api/admin/bots/{bot_id}")
def api_admin_delete_bot(
    bot_id: int, _: dict[str, Any] = Depends(require_admin_api)
) -> dict[str, bool]:
    """Delete a bot permanently."""
    if not delete_bot(bot_id):
        raise HTTPException(status_code=404, detail="Bot topilmadi")
    return {"deleted": True}


@app.get("/api/admin/orders")
def api_admin_list_orders(_: dict[str, Any] = Depends(require_admin_api)) -> dict[str, Any]:
    """List all custom bot orders."""
    orders = list_orders()
    return {"items": orders, "total": len(orders)}


@app.patch("/api/admin/orders/{order_id}")
def api_admin_update_order(
    order_id: int,
    payload: OrderUpdatePayload,
    _: dict[str, Any] = Depends(require_admin_api),
) -> dict[str, Any]:
    """Update order status and notes."""
    if payload.status not in VALID_ORDER_STATUSES:
        raise HTTPException(status_code=400, detail="Noto'g'ri buyurtma holati")
    updated = update_order(order_id, payload.status, payload.admin_notes.strip())
    if not updated:
        raise HTTPException(status_code=404, detail="Buyurtma topilmadi")
    return {"order": updated}


@app.delete("/api/admin/orders/{order_id}")
def api_admin_delete_order(
    order_id: int, _: dict[str, Any] = Depends(require_admin_api)
) -> dict[str, bool]:
    """Delete an order."""
    if not delete_order(order_id):
        raise HTTPException(status_code=404, detail="Buyurtma topilmadi")
    return {"deleted": True}


@app.get("/api/admin/settings")
def api_admin_get_settings(_: dict[str, Any] = Depends(require_admin_api)) -> dict[str, str]:
    """Return safe public settings (excluding password hash and secret)."""
    data = get_settings()
    data.pop("admin_password_hash", None)
    data.pop("session_secret", None)
    return data


@app.put("/api/admin/settings")
def api_admin_update_settings(
    payload: SettingsPayload, _: dict[str, Any] = Depends(require_admin_api)
) -> dict[str, Any]:
    """Update site brand and contact settings."""
    owner_tg = _normalize_tg_username(payload.owner_telegram)
    owner_url = _normalize_tg_url("", owner_tg)
    support_url = _normalize_tg_url(payload.support_channel, owner_tg)
    set_settings_bulk(
        {
            "brand_name": payload.brand_name.strip(),
            "owner_telegram": owner_tg,
            "owner_telegram_url": owner_url,
            "support_channel": support_url,
            "hero_uptime": payload.hero_uptime.strip(),
            "hero_response": payload.hero_response.strip(),
        }
    )
    return {"saved": True}


@app.post("/api/admin/change-password")
def api_admin_change_password(
    payload: ChangePasswordPayload, _: dict[str, Any] = Depends(require_admin_api)
) -> dict[str, bool]:
    """Change admin panel password after verifying current password."""
    stored_hash = get_setting("admin_password_hash", "")
    if not verify_password(payload.current_password, stored_hash):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Joriy parol noto'g'ri!",
        )
    set_setting("admin_password_hash", hash_password(payload.new_password))
    return {"updated": True}


@app.exception_handler(404)
async def not_found_handler(request: Request, exc: HTTPException):
    """Return JSON for API 404s and a clean HTML page for browser 404s."""
    if request.url.path.startswith("/api/"):
        return JSONResponse({"detail": exc.detail}, status_code=404)
    lang = _resolve_lang(request)
    return TEMPLATES.TemplateResponse(
        request,
        "404.html",
        {"lang": lang, "t": get_translations(lang), "settings": get_settings()},
        status_code=404,
    )
