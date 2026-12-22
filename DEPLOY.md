# ☁️ Uzbek Botlar — 24/7 Hosting (Railway / VPS) Qo‘llanmasi

Kompyuteringiz o‘chiq bo‘lganda ham sayt 24/7 ishlashi uchun loyiha **Railway**, **Render** yoki **VPS (Docker)** ga tayyor holatga keltirildi.

## 1-Usul: Railway (Eng oson, 2 daqiqada)
1. `https://railway.app` saytiga kiring (**New Project → Deploy from GitHub repo** yoki **Railway CLI**).
2. `uzbek_botlar` papkasini GitHub repozitoriyaga yuklab ulang (yoki Railway CLI orqali `railway up` qiling).
3. Railway avtomatik ravishda `Dockerfile` va `railway.toml` fayllarini o‘qib, `/health` tekshiruvi bilan 24/7 ishga tushiradi.
4. **Variables** bo‘limida quyidagilarni kiriting:
   - `ADMIN_USERNAME` = `admin`
   - `ADMIN_PASSWORD` = o‘zingiz xohlagan kuchli parol
   - `UZBEK_BOTLAR_SECRET` = uzun maxfiy kalit
5. **Networking → Generate Domain** tugmasini bosing — sizga tayyor `https://uzbek-botlar-....up.railway.app` link beriladi!
6. *(Ixtiyoriy)* Yangi qo‘shilgan botlar o‘chib ketmasligi uchun **Volume** qo‘shib `/app/data` ga ulang.

## 2-Usul: Linux VPS (Docker bilan)
```bash
cd uzbek_botlar
docker build -t uzbek-botlar .
docker run -d --name uzbek-botlar --restart always -p 80:8080 -e ADMIN_PASSWORD=kuchli_parol -v $(pwd)/data:/app/data uzbek-botlar
```
