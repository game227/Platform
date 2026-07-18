# dtm_platform

A Django-based educational platform scaffold with app modules for accounts, subjects, courses, lessons, exams, payments, dashboard, leaderboard, gamification, and core utilities.



# 🎓 DTM Online Academy

<p align="center">
Universitet kirish imtihonlariga tayyorlovchi zamonaviy onlayn ta'lim platformasi
</p>


## 📌 Loyiha haqida

**DTM Online Academy** — o‘quvchilarga universitet kirish imtihonlariga tayyorlanishda yordam beruvchi zamonaviy ta’lim platformasi.

Platformaning asosiy maqsadi — o‘quvchilarga sifatli video darslar, mavzu asosidagi testlar va natijalar tahlili orqali samarali tayyorgarlik imkoniyatini yaratish.

Loyiha oddiy kurs platformasi emas, balki kelajakda sun’iy intellekt yordamida o‘quvchining bilim darajasini tahlil qiluvchi va unga mos o‘quv yo‘lini tavsiya qiluvchi aqlli ta’lim tizimiga aylantiriladi.


---

# 🚀 Asosiy imkoniyatlar

## 👨‍🎓 Student tizimi

- Ro‘yxatdan o‘tish
- Tizimga kirish
- Kurslarni ko‘rish
- Video darslarni o‘rganish
- Mavzular bo‘yicha test ishlash
- Natijalarni ko‘rish
- O‘z rivojlanishini kuzatish


---

# 📚 Ta'lim arxitekturasi

Platforma quyidagi struktura asosida ishlaydi:


```
Subject (Fan)

        ↓

Course (Kurs)

        ↓

Topic (Mavzu)

        ↓

Lesson (Video dars)

        ↓

Question Bank (Savollar bazasi)

        ↓

Exam System

        ↓

Result
```


Ushbu struktura platformani kichik MVP versiyasidan katta ta’lim ekotizimigacha kengaytirish imkonini beradi.


---

# 📝 Test tizimi

Platformadagi test tizimi quyidagi imkoniyatlarga ega bo‘ladi:

- Mavzu bo‘yicha savollar tanlash
- Savollarni random tartibda chiqarish
- Javob variantlarini aralashtirish
- Javoblarni avtomatik tekshirish
- Natijalarni saqlash


Har bir savol:

- ma'lum bir mavzuga bog‘lanadi;
- qiyinchilik darajasiga ega bo‘ladi;
- javob variantlari bilan ishlaydi.


Qiyinchilik darajalari:

```
1 - Oson

2 - O‘rta

3 - Qiyin

4 - Ekspert
```


---

# 🧠 Kelajakdagi AI imkoniyatlari

Kelajakdagi versiyalarda quyidagi tizimlar qo‘shiladi:


## Adaptive Learning System

Tizim o‘quvchining natijalarini tahlil qilib:

- kuchsiz mavzularni aniqlaydi;
- qo‘shimcha darslarni tavsiya qiladi;
- individual o‘quv rejasini yaratadi.


Misol:

```
Matematika:

Algebra        85%

Geometriya     45%

Funksiya       70%
```


Natijada platforma o‘quvchiga:

"Geometriya mavzusini takrorlash tavsiya qilinadi"

kabi tavsiyalar beradi.


---

# 🛠 Texnologiyalar

## Backend

- Python
- Django
- Django REST Framework


## Database

- PostgreSQL


## Authentication

- JWT Authentication


## API Documentation

- Swagger / OpenAPI


## Development

- Git
- GitHub


---

# 🏗 Loyihaning strukturasi

```
dtm_platform/

│
├── accounts/
│   ├── User
│   ├── Authentication
│   └── Profile
│
├── education/
│   ├── Subject
│   ├── Course
│   ├── Topic
│   └── Lesson
│
├── exams/
│   ├── Question
│   ├── Answer
│   ├── TestAttempt
│   └── Result
│
├── progress/
│   └── Student Progress
│
└── config/
    └── Django Configuration
```


---

# 📊 Rivojlanish bosqichlari


## ✅ 1-bosqich: Rejalashtirish

Bajarilgan:

- Loyiha g‘oyasi
- Biznes logika
- Arxitektura
- Asosiy funksiyalar


---

## 🚧 2-bosqich: MVP ishlab chiqish

Hozirgi maqsad:

- Authentication
- Subject tizimi
- Course tizimi
- Topic tizimi
- Lesson tizimi
- Question Bank
- Test Engine
- Result tizimi


---

## 🔮 3-bosqich: Professional versiya

Rejalashtirilgan:

- To‘lov tizimi
- Oylik obuna
- Teacher dashboard
- Reyting tizimi
- Analytics
- Telegram bot integratsiyasi
- AI mentor
- AI savol generatori
- Adaptive Learning


---

# 🎯 Loyiha maqsadi

DTM Online Academy maqsadi:

> O‘quvchilarga shaxsiylashtirilgan, samarali va zamonaviy tayyorgarlik tizimini yaratish.


Platforma orqali har bir o‘quvchi:

- o‘z bilim darajasini biladi;
- xatolarini tahlil qiladi;
- kerakli mavzular ustida ishlaydi;
- yuqori natijaga erishish imkoniyatiga ega bo‘ladi.


---

# 👨‍💻 Developer

**Ozodbek Sadullayev**

Backend Developer


Texnologiyalar:

- Python
- Django
- Django REST Framework
- PostgreSQL


---

# 📄 License

Loyiha hozirda ishlab chiqish bosqichida.

Barcha huquqlar loyiha muallifiga tegishli.# Platform
