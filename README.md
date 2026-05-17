# 🖥️ TechZone - Kompyuter Do'koni Web Sayti

## Loyiha tuzilmasi
```
computer_shop/
├── app.py              # Asosiy Flask dastur
├── requirements.txt    # Kerakli kutubxonalar
├── data/
│   ├── products.json   # Mahsulotlar ma'lumotlari
│   └── orders.json     # Buyurtmalar (avtomatik yaratiladi)
└── templates/
    ├── base.html       # Asosiy shablom (navbar, footer)
    ├── index.html      # Bosh sahifa
    ├── products.html   # Mahsulotlar ro'yxati
    ├── product_detail.html  # Mahsulot sahifasi
    ├── cart.html       # Savat
    ├── checkout.html   # Buyurtma berish
    ├── order_success.html   # Muvaffaqiyatli buyurtma
    └── about.html      # Biz haqimizda
```

## O'rnatish va ishga tushirish

### 1. Virtual muhit yarating (tavsiya etiladi)
```bash
python -m venv venv

# Windows:
venv\Scripts\activate

# Mac/Linux:
source venv/bin/activate
```

### 2. Kerakli kutubxonalarni o'rnating
```bash
pip install -r requirements.txt
```

### 3. Ishga tushiring
```bash
python app.py
```

### 4. Brauzerda oching
```
http://localhost:5000
```

## Imkoniyatlar
- ✅ Bosh sahifa (slider, kategoriyalar, tavsiyalar)
- ✅ Mahsulotlar sahifasi (filter, qidiruv, saralash)
- ✅ Mahsulot batafsil sahifasi
- ✅ Savat (qo'shish, o'chirish, miqdor o'zgartirish)
- ✅ Buyurtma berish formasi
- ✅ Buyurtmalar JSON faylda saqlanadi
- ✅ Responsive dizayn (telefon, planshet, kompyuter)
- ✅ O'zbek tilida

## Mahsulot qo'shish
`data/products.json` faylini oching va yangi mahsulot qo'shing:
```json
{
    "id": 11,
    "name": "Mahsulot nomi",
    "category": "Kompyuterlar",
    "price": 5000000,
    "old_price": null,
    "description": "Tavsif...",
    "specs": ["Spec 1", "Spec 2"],
    "image": "image.svg",
    "featured": false,
    "stock": 10,
    "rating": 4.5
}
```

## Kategoriyalar
- Kompyuterlar
- Noutbuklar
- Monitorlar
- Aksessuarlar
- Komponentlar
