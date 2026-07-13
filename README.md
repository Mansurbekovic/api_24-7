# 🚗 Mashina API (FastAPI + PostgreSQL)

Avtomobillarni qo'shish, ko'rish, qidirish, tahrirlash va o'chirish uchun to'liq REST API.

## Imkoniyatlar
- To'liq CRUD: `POST /cars`, `GET /cars`, `GET /cars/{id}`, `PUT /cars/{id}`, `DELETE /cars/{id}`
- Filtrlash: marka, model, narx oralig'i, yil oralig'i, mavjudligi bo'yicha
- Pagination va saralash (`page`, `page_size`, `sort_by`, `order`)
- Avtomatik Swagger hujjatlari: `/docs` va `/redoc`
- `X-API-Key` header orqali yozish (POST/PUT/DELETE) amallarini himoyalash
- `/health` endpoint — baza ulanishini va serverni tekshirish uchun

---

## 1) Render'ga BIR MARTA yuklash (eng tez yo'l — render.yaml orqali)

1. Ushbu papkani (yoki uning tarkibini) GitHub'dagi yangi repo'ga yuklang.
2. https://render.com saytida ro'yxatdan o'ting/kiring.
3. **New +** → **Blueprint** → GitHub repo'ingizni tanlang.
4. Render `render.yaml` faylini avtomatik topadi va:
   - `mashina-db` nomli **bepul PostgreSQL** bazasini yaratadi,
   - `mashina-api` nomli **Web Service**'ni yaratadi va bazaga avtomatik ulaydi,
   - `ADMIN_API_KEY` ni avtomatik generatsiya qiladi (buni keyin Environment bo'limidan ko'rib, saqlab qo'ying).
5. **Apply/Deploy** tugmasini bosing — 2-5 daqiqada API tayyor bo'ladi.
6. Sizga `https://mashina-api.onrender.com` kabi manzil beriladi. Hujjatlarni ko'rish uchun: `https://mashina-api.onrender.com/docs`

### Agar render.yaml ishlatmasangiz (qo'lda sozlash)
1. Render'da **New +** → **PostgreSQL** — bazani yarating, "Internal Database URL"ni nusxa oling.
2. **New +** → **Web Service** — GitHub repo'ingizni ulang.
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
3. **Environment** bo'limiga qo'shing:
   - `DATABASE_URL` = bazaning Internal Database URL manzili
   - `ADMIN_API_KEY` = o'zingiz xohlagan maxfiy kalit (masalan `super-maxfiy-123`)
4. Deploy qiling.

---

## 2) 24/7 ishlashi haqida — MUHIM

Render'ning **bepul (Free) tarif** rejasidagi web servislar 15 daqiqa faoliyatsizlikdan so'ng **uxlab qoladi** va keyingi so'rovda ~30-60 soniya "uyg'onish" vaqti ketadi. Bu Render'ning o'zining cheklovi bo'lib, kodga bog'liq emas — buni chetlab o'tishning 2 yo'li bor:

**A. Eng ishonchli yo'l — pullik reja.** Render Dashboard → Service → Settings → Instance Type'dan **Starter** ($7/oy) tarifga o'ting. Bu holda server hech qachon uxlamaydi, chinakam 24/7 ishlaydi.

**B. Bepul yo'l — "uyg'otib turish" (keep-alive).** Bepul tashqi xizmat (masalan [cron-job.org](https://cron-job.org) yoki [UptimeRobot](https://uptimerobot.com)) yordamida `https://sizning-apingiz.onrender.com/health` manzilini har 5-10 daqiqada bir marta ping qiling. Bu server uxlab qolishining oldini oladi, lekin Render bepul tarifda bazasi ham 90 kundan keyin **avtomatik o'chib ketishi** mumkinligini yodda tuting — uzoq muddatli loyiha uchun baribir pullik rejani tavsiya qilaman.

`/health` endpoint aynan shu maqsadda (ping qilish uchun) qo'shilgan — u ham serverni, ham bazaga ulanishni tekshiradi.

---

## 3) Lokal (kompyuteringizda) ishga tushirish

```bash
python -m venv venv
source venv/bin/activate       # Windows: venv\Scripts\activate
pip install -r requirements.txt

# .env.example faylidan nusxa olib, o'zingizniki qiling
cp .env.example .env
# .env faylida DATABASE_URL ni to'g'rilang (yoki shunchaki SQLite bilan qoldiring - avtomatik ishlaydi)

uvicorn app.main:app --reload
```

So'ng brauzerda: http://127.0.0.1:8000/docs

---

## 4) API'dan foydalanish namunalari

### Mashina qo'shish
```bash
curl -X POST https://sizning-apingiz.onrender.com/cars \
  -H "Content-Type: application/json" \
  -H "X-API-Key: sizning-maxfiy-kalitingiz" \
  -d '{
    "brand": "Chevrolet",
    "model": "Cobalt",
    "year": 2022,
    "price": 13500,
    "color": "Oq",
    "mileage": 35000,
    "fuel_type": "Benzin",
    "transmission": "Avtomat"
  }'
```

### Barcha mashinalarni ko'rish (filtr bilan)
```bash
curl "https://sizning-apingiz.onrender.com/cars?brand=Chevrolet&min_price=10000&max_price=20000&page=1&page_size=10"
```

### Bitta mashinani ko'rish
```bash
curl https://sizning-apingiz.onrender.com/cars/1
```

### Tahrirlash
```bash
curl -X PUT https://sizning-apingiz.onrender.com/cars/1 \
  -H "Content-Type: application/json" \
  -H "X-API-Key: sizning-maxfiy-kalitingiz" \
  -d '{"price": 12900}'
```

### O'chirish
```bash
curl -X DELETE https://sizning-apingiz.onrender.com/cars/1 \
  -H "X-API-Key: sizning-maxfiy-kalitingiz"
```

---

## 5) Loyiha tuzilishi

```
mashina-api/
├── app/
│   ├── __init__.py
│   ├── main.py         # FastAPI ilovasi va barcha endpointlar
│   ├── models.py       # SQLAlchemy jadval (Car)
│   ├── schemas.py      # Pydantic sxemalari (validatsiya)
│   ├── crud.py         # Baza bilan ishlash funksiyalari
│   ├── database.py     # PostgreSQL ulanish sozlamalari
│   └── auth.py         # X-API-Key himoyasi
├── requirements.txt
├── render.yaml          # Render uchun avtomatik konfiguratsiya
├── .env.example
└── README.md
```

## 6) Xavfsizlik eslatmasi
`ADMIN_API_KEY` o'rnatilmasa, POST/PUT/DELETE amallari HAR KIMGA ochiq bo'ladi. Production'da albatta Render Environment Variables bo'limida kuchli kalit o'rnating va uni frontend/admin panelingizda `X-API-Key` header sifatida yuboring.
