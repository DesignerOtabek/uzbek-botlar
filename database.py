"""SQLite database layer for Uzbek Botlar platform."""

from __future__ import annotations

import json
import os
import sqlite3
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterator

BASE_DIR = Path(__file__).resolve().parent
DEFAULT_DB_PATH = BASE_DIR / "data" / "uzbek_botlar.db"


def get_db_path() -> Path:
    """Return active SQLite database path (overridable via UZBEK_BOTLAR_DB)."""
    override = os.environ.get("UZBEK_BOTLAR_DB")
    if override:
        return Path(override)
    return DEFAULT_DB_PATH


def get_uploads_dir() -> Path:
    """Return persistent directory for admin-uploaded bot images."""
    uploads = get_db_path().parent / "uploads"
    uploads.mkdir(parents=True, exist_ok=True)
    return uploads


def utc_now_iso() -> str:
    """Return current UTC timestamp in ISO-8601 format."""
    return datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S")


@contextmanager
def get_connection() -> Iterator[sqlite3.Connection]:
    """Yield a configured SQLite connection with row factory and WAL mode."""
    db_path = get_db_path()
    db_path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(db_path), timeout=15.0)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL;")
    conn.execute("PRAGMA foreign_keys=ON;")
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def init_db() -> None:
    """Create database tables if they do not exist."""
    with get_connection() as conn:
        conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS bots (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                slug TEXT NOT NULL UNIQUE,
                name TEXT NOT NULL,
                telegram_username TEXT NOT NULL,
                telegram_url TEXT NOT NULL,
                category TEXT NOT NULL DEFAULT 'automation',
                status TEXT NOT NULL DEFAULT 'active',
                is_featured INTEGER NOT NULL DEFAULT 0,
                is_published INTEGER NOT NULL DEFAULT 1,
                sort_order INTEGER NOT NULL DEFAULT 100,
                accent_color TEXT NOT NULL DEFAULT '#0EA5E9',
                icon_emoji TEXT NOT NULL DEFAULT '🤖',
                image_url TEXT NOT NULL DEFAULT '',
                badge_text TEXT NOT NULL DEFAULT 'PRO',
                price_label_uz TEXT NOT NULL DEFAULT 'Kelishilgan',
                price_label_ru TEXT NOT NULL DEFAULT 'Договорная',
                price_label_en TEXT NOT NULL DEFAULT 'Custom',
                tagline_uz TEXT NOT NULL DEFAULT '',
                tagline_ru TEXT NOT NULL DEFAULT '',
                tagline_en TEXT NOT NULL DEFAULT '',
                description_uz TEXT NOT NULL DEFAULT '',
                description_ru TEXT NOT NULL DEFAULT '',
                description_en TEXT NOT NULL DEFAULT '',
                features_json TEXT NOT NULL DEFAULT '[]',
                tech_stack_json TEXT NOT NULL DEFAULT '[]',
                architecture_json TEXT NOT NULL DEFAULT '{}',
                metrics_json TEXT NOT NULL DEFAULT '[]',
                faq_json TEXT NOT NULL DEFAULT '[]',
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS orders (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                tracking_code TEXT NOT NULL UNIQUE,
                client_name TEXT NOT NULL,
                client_telegram TEXT NOT NULL,
                client_phone TEXT NOT NULL DEFAULT '',
                bot_type TEXT NOT NULL,
                budget_estimate TEXT NOT NULL DEFAULT '',
                selected_modules_json TEXT NOT NULL DEFAULT '[]',
                timeline TEXT NOT NULL DEFAULT 'standard',
                description TEXT NOT NULL DEFAULT '',
                language TEXT NOT NULL DEFAULT 'uz',
                status TEXT NOT NULL DEFAULT 'new',
                admin_notes TEXT NOT NULL DEFAULT '',
                created_at TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS settings (
                key TEXT PRIMARY KEY,
                value TEXT NOT NULL
            );
            """
        )
        cols = {
            row["name"]
            for row in conn.execute("PRAGMA table_info(bots)").fetchall()
        }
        if "image_url" not in cols:
            conn.execute(
                "ALTER TABLE bots ADD COLUMN image_url TEXT NOT NULL DEFAULT ''"
            )


def _safe_json_loads(raw: str | None, fallback: Any) -> Any:
    if not raw:
        return fallback
    try:
        return json.loads(raw)
    except (json.JSONDecodeError, TypeError):
        return fallback


def serialize_bot(row: sqlite3.Row) -> dict[str, Any]:
    """Convert a SQLite bot row into a JSON-serializable dictionary."""
    data = dict(row)
    data["is_featured"] = bool(data["is_featured"])
    data["is_published"] = bool(data["is_published"])
    data["features"] = _safe_json_loads(data.pop("features_json", "[]"), [])
    data["tech_stack"] = _safe_json_loads(data.pop("tech_stack_json", "[]"), [])
    data["architecture"] = _safe_json_loads(data.pop("architecture_json", "{}"), {})
    data["metrics"] = _safe_json_loads(data.pop("metrics_json", "[]"), [])
    data["faq"] = _safe_json_loads(data.pop("faq_json", "[]"), [])
    return data


def serialize_order(row: sqlite3.Row) -> dict[str, Any]:
    """Convert a SQLite order row into a JSON-serializable dictionary."""
    data = dict(row)
    data["selected_modules"] = _safe_json_loads(
        data.pop("selected_modules_json", "[]"), []
    )
    return data


def list_bots(
    *,
    published_only: bool = True,
    category: str | None = None,
    query: str | None = None,
    featured_only: bool = False,
) -> list[dict[str, Any]]:
    """Fetch bots filtered by publication status, category, and search query."""
    clauses: list[str] = []
    params: list[Any] = []

    if published_only:
        clauses.append("is_published = 1")
    if featured_only:
        clauses.append("is_featured = 1")
    if category and category != "all":
        clauses.append("category = ?")
        params.append(category)
    if query:
        q = f"%{query.strip().lower()}%"
        clauses.append(
            "(LOWER(name) LIKE ? OR LOWER(telegram_username) LIKE ? OR "
            "LOWER(tagline_uz) LIKE ? OR LOWER(tagline_ru) LIKE ? OR "
            "LOWER(tagline_en) LIKE ? OR LOWER(tech_stack_json) LIKE ?)"
        )
        params.extend([q, q, q, q, q, q])

    where_sql = f"WHERE {' AND '.join(clauses)}" if clauses else ""
    sql = (
        f"SELECT * FROM bots {where_sql} "
        "ORDER BY is_featured DESC, sort_order ASC, id ASC"
    )
    with get_connection() as conn:
        rows = conn.execute(sql, params).fetchall()
    return [serialize_bot(r) for r in rows]


def get_bot_by_slug(slug: str, *, published_only: bool = True) -> dict[str, Any] | None:
    """Fetch a single bot by slug."""
    sql = "SELECT * FROM bots WHERE slug = ?"
    if published_only:
        sql += " AND is_published = 1"
    with get_connection() as conn:
        row = conn.execute(sql, (slug,)).fetchone()
    return serialize_bot(row) if row else None


def get_bot_by_id(bot_id: int) -> dict[str, Any] | None:
    """Fetch a single bot by primary key."""
    with get_connection() as conn:
        row = conn.execute("SELECT * FROM bots WHERE id = ?", (bot_id,)).fetchone()
    return serialize_bot(row) if row else None


def create_bot(payload: dict[str, Any]) -> dict[str, Any]:
    """Insert a new bot record and return it."""
    now = utc_now_iso()
    with get_connection() as conn:
        cur = conn.execute(
            """
            INSERT INTO bots (
                slug, name, telegram_username, telegram_url, category, status,
                is_featured, is_published, sort_order, accent_color, icon_emoji,
                image_url, badge_text, price_label_uz, price_label_ru, price_label_en,
                tagline_uz, tagline_ru, tagline_en,
                description_uz, description_ru, description_en,
                features_json, tech_stack_json, architecture_json,
                metrics_json, faq_json, created_at, updated_at
            ) VALUES (
                ?, ?, ?, ?, ?, ?,
                ?, ?, ?, ?, ?,
                ?, ?, ?, ?, ?,
                ?, ?, ?,
                ?, ?, ?,
                ?, ?, ?,
                ?, ?, ?, ?
            )
            """,
            (
                payload["slug"],
                payload["name"],
                payload["telegram_username"],
                payload["telegram_url"],
                payload.get("category", "automation"),
                payload.get("status", "active"),
                1 if payload.get("is_featured") else 0,
                1 if payload.get("is_published", True) else 0,
                int(payload.get("sort_order", 100)),
                payload.get("accent_color", "#0EA5E9"),
                payload.get("icon_emoji", "🤖"),
                payload.get("image_url", ""),
                payload.get("badge_text", "PRO"),
                payload.get("price_label_uz", "Kelishilgan"),
                payload.get("price_label_ru", "Договорная"),
                payload.get("price_label_en", "Custom"),
                payload.get("tagline_uz", ""),
                payload.get("tagline_ru", ""),
                payload.get("tagline_en", ""),
                payload.get("description_uz", ""),
                payload.get("description_ru", ""),
                payload.get("description_en", ""),
                json.dumps(payload.get("features", []), ensure_ascii=False),
                json.dumps(payload.get("tech_stack", []), ensure_ascii=False),
                json.dumps(payload.get("architecture", {}), ensure_ascii=False),
                json.dumps(payload.get("metrics", []), ensure_ascii=False),
                json.dumps(payload.get("faq", []), ensure_ascii=False),
                now,
                now,
            ),
        )
        new_id = cur.lastrowid
    bot = get_bot_by_id(int(new_id))
    assert bot is not None
    return bot


def update_bot(bot_id: int, payload: dict[str, Any]) -> dict[str, Any] | None:
    """Update an existing bot record."""
    existing = get_bot_by_id(bot_id)
    if not existing:
        return None
    now = utc_now_iso()
    with get_connection() as conn:
        conn.execute(
            """
            UPDATE bots SET
                slug = ?, name = ?, telegram_username = ?, telegram_url = ?,
                category = ?, status = ?, is_featured = ?, is_published = ?,
                sort_order = ?, accent_color = ?, icon_emoji = ?, image_url = ?, badge_text = ?,
                price_label_uz = ?, price_label_ru = ?, price_label_en = ?,
                tagline_uz = ?, tagline_ru = ?, tagline_en = ?,
                description_uz = ?, description_ru = ?, description_en = ?,
                features_json = ?, tech_stack_json = ?, architecture_json = ?,
                metrics_json = ?, faq_json = ?, updated_at = ?
            WHERE id = ?
            """,
            (
                payload.get("slug", existing["slug"]),
                payload.get("name", existing["name"]),
                payload.get("telegram_username", existing["telegram_username"]),
                payload.get("telegram_url", existing["telegram_url"]),
                payload.get("category", existing["category"]),
                payload.get("status", existing["status"]),
                1 if payload.get("is_featured", existing["is_featured"]) else 0,
                1 if payload.get("is_published", existing["is_published"]) else 0,
                int(payload.get("sort_order", existing["sort_order"])),
                payload.get("accent_color", existing["accent_color"]),
                payload.get("icon_emoji", existing["icon_emoji"]),
                payload.get("image_url", existing.get("image_url", "")),
                payload.get("badge_text", existing["badge_text"]),
                payload.get("price_label_uz", existing["price_label_uz"]),
                payload.get("price_label_ru", existing["price_label_ru"]),
                payload.get("price_label_en", existing["price_label_en"]),
                payload.get("tagline_uz", existing["tagline_uz"]),
                payload.get("tagline_ru", existing["tagline_ru"]),
                payload.get("tagline_en", existing["tagline_en"]),
                payload.get("description_uz", existing["description_uz"]),
                payload.get("description_ru", existing["description_ru"]),
                payload.get("description_en", existing["description_en"]),
                json.dumps(
                    payload.get("features", existing["features"]), ensure_ascii=False
                ),
                json.dumps(
                    payload.get("tech_stack", existing["tech_stack"]),
                    ensure_ascii=False,
                ),
                json.dumps(
                    payload.get("architecture", existing["architecture"]),
                    ensure_ascii=False,
                ),
                json.dumps(
                    payload.get("metrics", existing["metrics"]), ensure_ascii=False
                ),
                json.dumps(payload.get("faq", existing["faq"]), ensure_ascii=False),
                now,
                bot_id,
            ),
        )
    return get_bot_by_id(bot_id)


def toggle_bot_flag(bot_id: int, field: str) -> dict[str, Any] | None:
    """Toggle either is_published or is_featured on a bot."""
    if field not in {"is_published", "is_featured"}:
        raise ValueError("Unsupported toggle field")
    existing = get_bot_by_id(bot_id)
    if not existing:
        return None
    new_val = 0 if existing[field] else 1
    with get_connection() as conn:
        conn.execute(
            f"UPDATE bots SET {field} = ?, updated_at = ? WHERE id = ?",
            (new_val, utc_now_iso(), bot_id),
        )
    return get_bot_by_id(bot_id)


def delete_bot(bot_id: int) -> bool:
    """Delete a bot by ID."""
    with get_connection() as conn:
        cur = conn.execute("DELETE FROM bots WHERE id = ?", (bot_id,))
        return cur.rowcount > 0


def create_order(payload: dict[str, Any]) -> dict[str, Any]:
    """Insert a custom bot order / inquiry."""
    now = utc_now_iso()
    with get_connection() as conn:
        cur = conn.execute(
            """
            INSERT INTO orders (
                tracking_code, client_name, client_telegram, client_phone,
                bot_type, budget_estimate, selected_modules_json, timeline,
                description, language, status, admin_notes, created_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                payload["tracking_code"],
                payload["client_name"],
                payload["client_telegram"],
                payload.get("client_phone", ""),
                payload["bot_type"],
                payload.get("budget_estimate", ""),
                json.dumps(payload.get("selected_modules", []), ensure_ascii=False),
                payload.get("timeline", "standard"),
                payload.get("description", ""),
                payload.get("language", "uz"),
                "new",
                "",
                now,
            ),
        )
        new_id = cur.lastrowid
        row = conn.execute(
            "SELECT * FROM orders WHERE id = ?", (new_id,)
        ).fetchone()
    assert row is not None
    return serialize_order(row)


def list_orders() -> list[dict[str, Any]]:
    """Return all orders newest first."""
    with get_connection() as conn:
        rows = conn.execute("SELECT * FROM orders ORDER BY id DESC").fetchall()
    return [serialize_order(r) for r in rows]


def update_order(order_id: int, status: str, admin_notes: str) -> dict[str, Any] | None:
    """Update order status and admin notes."""
    with get_connection() as conn:
        cur = conn.execute(
            "UPDATE orders SET status = ?, admin_notes = ? WHERE id = ?",
            (status, admin_notes, order_id),
        )
        if cur.rowcount == 0:
            return None
        row = conn.execute(
            "SELECT * FROM orders WHERE id = ?", (order_id,)
        ).fetchone()
    return serialize_order(row) if row else None


def delete_order(order_id: int) -> bool:
    """Delete an order by ID."""
    with get_connection() as conn:
        cur = conn.execute("DELETE FROM orders WHERE id = ?", (order_id,))
        return cur.rowcount > 0


def get_settings() -> dict[str, str]:
    """Return all site settings as a dict."""
    with get_connection() as conn:
        rows = conn.execute("SELECT key, value FROM settings").fetchall()
    return {row["key"]: row["value"] for row in rows}


def get_setting(key: str, default: str = "") -> str:
    """Fetch a single setting value."""
    with get_connection() as conn:
        row = conn.execute(
            "SELECT value FROM settings WHERE key = ?", (key,)
        ).fetchone()
    return row["value"] if row else default


def set_setting(key: str, value: str) -> None:
    """Insert or update a setting."""
    with get_connection() as conn:
        conn.execute(
            """
            INSERT INTO settings (key, value) VALUES (?, ?)
            ON CONFLICT(key) DO UPDATE SET value = excluded.value
            """,
            (key, value),
        )


def set_settings_bulk(items: dict[str, str]) -> None:
    """Update multiple settings atomically."""
    with get_connection() as conn:
        for key, value in items.items():
            conn.execute(
                """
                INSERT INTO settings (key, value) VALUES (?, ?)
                ON CONFLICT(key) DO UPDATE SET value = excluded.value
                """,
                (key, str(value)),
            )
