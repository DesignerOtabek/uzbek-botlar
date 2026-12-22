# 🚀 Uzbek Botlar — PRO Telegram Botlar Platformasi

**Uzbek Botlar** — bu Telegram botlaringiz katalogi, PRO texnik sahifalar, interaktiv narx kalkulyatori, buyurtmalar CRM tizimi va himoyalangan Web Admin Panelni o‘z ichiga olgan zamonaviy FastAPI + SQLite veb-platformasidir.

## ✨ Asosiy Imkoniyatlar
- **Flagship Botlar Boshlang‘ich Bazasi:**
  - **SMM Boy Bot** (`@smm_boy_app` — [t.me/smm_boy_app](https://t.me/smm_boy_app))
  - **Avto-Xabar PRO** (`@Avto_xabar_app` — [t.me/Avto_xabar_app](https://t.me/Avto_xabar_app))
- **3 Tilda Interfeys:** O‘zbekcha (`uz`), Русский (`ru`), English (`en`).
- **PRO Bot Sahifalari:** Har bir bot uchun alohida `/bots/<slug>` sahifa (funksiyalar, texnologik stek, arxitektura, xavfsizlik tamoyillari va FAQ).
- **Interaktiv Kalkulyator & Buyurtma:** Mijozlar bot turini va modullarni tanlab taxminiy byudjetni hisoblaydi va buyurtma yuboradi (avtomatik `UB-2026-XXXX` kodi va `@otabek_boy` ga tayyor Telegram xabar havolasi yaratiladi).
- **Admin Panel (`/admin`):**
  - Yangi bot qo‘shish, tahrirlash, yashirish/chiqarish, TOP ro‘yxatga belgilash, o‘chirish.
  - Buyurtmalarni boshqarish (holatni yangilash va izoh yozish).
  - Sayt sozlamalari va admin parolini o‘zgartirish.

## ⚙️ Ishga Tushirish (Windows)
1. `START_UZBEK_BOTLAR.bat` faylini ikki marta bosing (yoki terminalda):
   ```cmd
   cd C:\Users\Otabek\Desktop\bro\uzbek_botlar
   python -m uvicorn app:app --host 127.0.0.1 --port 8080
   ```
2. Brauzerda oching:
   - Asosiy sayt: `http://127.0.0.1:8080`
   - Admin Panel: `http://127.0.0.1:8080/admin`

## 🔐 Admin Panelga Kirish (Standart)
- **Login:** `admin`
- **Parol:** `uzbekbotlar2026` *(birinchi kirishdan so‘ng Admin Panel → Sozlamalar bo‘limidan parolni almashtirishingiz mumkin)*

## 🧪 Testlarni Ishga Tushirish
```cmd
pytest -v
```
