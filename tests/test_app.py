"""Automated end-to-end tests for Uzbek Botlar platform."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from app import app  # noqa: E402


@pytest.fixture()
def client(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    db_file = tmp_path / "test_uzbek_botlar.db"
    monkeypatch.setenv("UZBEK_BOTLAR_DB", str(db_file))
    monkeypatch.setenv("UZBEK_BOTLAR_SECRET", "test-secret-key")
    monkeypatch.setenv("ADMIN_PASSWORD", "testpass123")
    with TestClient(app) as test_client:
        yield test_client


def test_health_and_multilang_home(client: TestClient):
    res = client.get("/health")
    assert res.status_code == 200
    assert res.json()["status"] == "ok"

    for lang in ("uz", "ru", "en"):
        page = client.get(f"/?lang={lang}")
        assert page.status_code == 200
        assert "@smm_boy_app" in page.text
        assert "@Avto_xabar_app" in page.text
        assert "@otabek_boy" in page.text


def test_bot_detail_pages_and_404(client: TestClient):
    res1 = client.get("/bots/smm-boy-bot")
    assert res1.status_code == 200
    assert "SMM Boy Bot" in res1.text

    res2 = client.get("/bots/avto-xabar-pro")
    assert res2.status_code == 200
    assert "Avto-Xabar PRO" in res2.text

    missing = client.get("/bots/non-existent-bot")
    assert missing.status_code == 404


def test_public_bots_api_filter_and_search(client: TestClient):
    res = client.get("/api/bots?category=marketplace")
    assert res.status_code == 200
    data = res.json()
    assert data["total"] == 1
    assert data["items"][0]["slug"] == "smm-boy-bot"

    search = client.get("/api/bots?q=Telethon")
    assert search.status_code == 200
    assert search.json()["items"][0]["slug"] == "avto-xabar-pro"


def test_create_custom_order_and_tg_link(client: TestClient):
    res = client.post(
        "/api/orders",
        json={
            "client_name": "Jasur",
            "client_telegram": "jasur_dev",
            "client_phone": "+998901112233",
            "bot_type": "AI Bot",
            "budget_estimate": "$300",
            "selected_modules": ["Click/Payme", "Web Admin"],
            "timeline": "express",
            "description": "Gemini AI yordamchi bot kerak",
            "language": "uz",
        },
    )
    assert res.status_code == 201
    body = res.json()
    assert body["order"]["tracking_code"].startswith("UB-2026-")
    assert body["order"]["client_telegram"] == "@jasur_dev"
    assert body["telegram_link"].startswith("https://t.me/otabek_boy?text=")


def test_admin_auth_and_bot_crud(client: TestClient):
    # Unauthenticated checks
    redir = client.get("/admin", follow_redirects=False)
    assert redir.status_code == 302
    assert "/admin/login" in redir.headers["location"]

    unauth_api = client.post(
        "/api/admin/bots",
        json={
            "name": "Unauthorized Bot",
            "telegram_username": "@unauth_bot",
            "tagline_uz": "Test tagline",
        },
    )
    assert unauth_api.status_code == 401

    # Wrong password rejected
    bad_login = client.post(
        "/admin/login",
        data={"username": "admin", "password": "wrongpassword"},
        follow_redirects=False,
    )
    assert bad_login.status_code == 401

    # Valid login sets session cookie
    login = client.post(
        "/admin/login",
        data={"username": "admin", "password": "testpass123"},
        follow_redirects=False,
    )
    assert login.status_code == 302
    assert "/admin" in login.headers["location"]

    # Create new bot
    create_res = client.post(
        "/api/admin/bots",
        json={
            "name": "Musiqa Boy Bot",
            "telegram_username": "https://t.me/musiqa_boy_test",
            "category": "media",
            "icon_emoji": "🎵",
            "tagline_uz": "YouTube va Instagramdan tezkor musiqa yuklovchi PRO bot.",
            "tech_stack": ["Python 3.12", "Aiogram 3", "FFmpeg"],
            "features": [
                {
                    "icon": "🎧",
                    "title_uz": "MP3 & Video yuklash",
                    "desc_uz": "Yuqori sifatli audio qirqish",
                }
            ],
        },
    )
    assert create_res.status_code == 201
    created = create_res.json()["bot"]
    bot_id = created["id"]
    assert created["slug"] == "musiqa-boy-bot"
    assert created["telegram_username"] == "@musiqa_boy_test"
    assert created["telegram_url"] == "https://t.me/musiqa_boy_test"

    # Verify visible on public site
    detail = client.get("/bots/musiqa-boy-bot")
    assert detail.status_code == 200
    assert "Musiqa Boy Bot" in detail.text

    # Toggle hide -> 404 on public site
    toggle = client.patch(f"/api/admin/bots/{bot_id}/toggle?field=is_published")
    assert toggle.status_code == 200
    assert toggle.json()["bot"]["is_published"] is False
    assert client.get("/bots/musiqa-boy-bot").status_code == 404

    # Update bot
    update_res = client.put(
        f"/api/admin/bots/{bot_id}",
        json={
            "name": "Musiqa Boy PRO",
            "slug": "musiqa-boy-bot",
            "telegram_username": "@musiqa_boy_test",
            "is_published": True,
            "tagline_uz": "Yangilangan musiqa bot tavsifi.",
        },
    )
    assert update_res.status_code == 200
    assert update_res.json()["bot"]["name"] == "Musiqa Boy PRO"

    # Delete bot
    del_res = client.delete(f"/api/admin/bots/{bot_id}")
    assert del_res.status_code == 200
    assert del_res.json()["deleted"] is True


def test_admin_orders_and_settings(client: TestClient):
    client.post(
        "/api/orders",
        json={
            "client_name": "Ali",
            "client_telegram": "@ali_uz",
            "bot_type": "Automation",
        },
    )
    client.post(
        "/admin/login",
        data={"username": "admin", "password": "testpass123"},
        follow_redirects=False,
    )
    orders = client.get("/api/admin/orders").json()["items"]
    assert len(orders) == 1
    order_id = orders[0]["id"]

    upd = client.patch(
        f"/api/admin/orders/{order_id}",
        json={"status": "in_progress", "admin_notes": "Aloqaga chiqildi"},
    )
    assert upd.status_code == 200
    assert upd.json()["order"]["status"] == "in_progress"

    settings_res = client.put(
        "/api/admin/settings",
        json={
            "brand_name": "Uzbek Botlar PRO",
            "owner_telegram": "@otabek_boy",
            "support_channel": "https://t.me/smm_boy_app",
            "hero_uptime": "99.98%",
            "hero_response": "< 90ms",
        },
    )
    assert settings_res.status_code == 200
    assert "Uzbek Botlar PRO" in client.get("/").text


def test_admin_image_upload(client: TestClient):
    client.post(
        "/admin/login",
        data={"username": "admin", "password": "testpass123"},
        follow_redirects=False,
    )
    upload = client.post(
        "/api/admin/upload-image",
        files={"file": ("logo.png", b"\x89PNG\r\n\x1a\nfake", "image/png")},
    )
    assert upload.status_code == 200
    url = upload.json()["image_url"]
    assert url.startswith("/uploads/bot_")
    served = client.get(url)
    assert served.status_code == 200
    assert served.content.startswith(b"\x89PNG")
