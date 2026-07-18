# DTM ONLINE ACADEMY
## PROJECT REQUIREMENTS DOCUMENT

Version: 1.0

Project Type:
Online Education Platform (LMS)

Technology:
Django + PostgreSQL + HTML/CSS/JavaScript

Author:
Ozodbek Sadullayev

---

# 1. PROJECT OVERVIEW

DTM Online Academy — bu O‘zbekiston universitetlariga kirish imtihonlariga tayyorlanayotgan o‘quvchilar uchun yaratiladigan zamonaviy onlayn ta’lim platformasi.

Platformaning asosiy maqsadi:

- o‘quvchilarga sifatli ta’limni istalgan joydan taqdim etish;
- repetitorlik va yo‘l xarajatlarini kamaytirish;
- o‘quvchining bilim darajasini doimiy nazorat qilish;
- test natijalari asosida rivojlanishini ko‘rsatish;
- universitetga kirish imkoniyatini oshirish.

Bu oddiy video kurs platformasi emas.

Bu:

Learning System +
Exam System +
Progress Tracking +
Gamification +
Analytics System

birlashtirilgan to‘liq ta’lim ekotizimi bo‘ladi.

---

# 2. PROJECT PROBLEM

Hozirgi muammolar:

## Ta’lim muammolari:

- Ko‘plab o‘quvchilar sifatli repetitorga ega emas.
- Hududlarda kuchli o‘qituvchilar yetishmaydi.
- O‘quvchilar uzoq masofa bosib o‘quv markazlariga boradi.
- Maktab ta’limi har doim ham yetarli bo‘lmaydi.
- O‘quvchi o‘z bilim darajasini aniq bilmaydi.


## Motivatsiya muammolari:

- O‘quvchilar muntazam shug‘ullanmaydi.
- Natijalarini kuzatib bora olmaydi.
- Raqobat va rag‘bat tizimi mavjud emas.


---

# 3. PROJECT SOLUTION

Platforma quyidagilarni beradi:

- Video darslar
- Test tizimi
- Avtomatik tekshirish
- Reyting tizimi
- XP tizimi
- Progress statistikasi
- Obuna asosidagi foydalanish
- Shaxsiy dashboard

---

# 4. TARGET USERS


## Primary Users

### Student

Asosiy foydalanuvchi.

Yuqori maktab o‘quvchilari.

---

## Secondary Users

### Teacher

Ta’lim kontenti yaratuvchisi.

---

### Observer

Kuzatuvchi.

Masalan:

- ta’lim nazoratchisi;
- loyiha hamkori;
- statistikani ko‘ruvchi shaxs.

---

## System Managers

### Admin

Platforma boshqaruvchisi.


### Super Admin

Platformaning eng yuqori darajadagi boshqaruvchisi.


---

# 5. USER ROLES


## 5.1 SUPER ADMIN

Eng yuqori huquqli foydalanuvchi.


Super Admin imkoniyatlari:


### User Management

- Student boshqarish
- Teacher boshqarish
- Admin yaratish
- Admin o‘chirish
- Observer yaratish


### Permission Management

- Rollarni boshqarish
- Permission yaratish
- Permission o‘chirish


### System Management

- Platform sozlamalari
- Payment sozlamalari
- Security sozlamalari
- Backup boshqaruvi
- Maintenance mode


### Content Management

- Fanlar
- Kurslar
- Darslar
- Testlar


### Founder Management

- Founder qo‘shish
- Founder o‘chirish
- Founder tahrirlash


### Important Rule:

Faqat Super Admin:

- Admin rolini o‘zgartira oladi.
- Admin yaratadi.
- Admin huquqlarini boshqaradi.


Hech qanday Admin boshqa Admin yoki Super Admin rolini o‘zgartira olmaydi.


---

# 5.2 ADMIN


Admin quyidagilarni boshqaradi:


## Student Management

- Student ko‘rish
- Statistikalarni ko‘rish
- Faollik nazorati


## Teacher Management

- Teacher yaratish
- Teacher boshqarish


## Education Management

- Fanlar
- Kurslar
- Darslar
- Testlar


## Payment Management

- To‘lovlarni ko‘rish
- Obunalarni nazorat qilish


Admin cheklovlari:


Admin:

❌ Super Adminni o‘zgartira olmaydi

❌ Boshqa Admin rolini o‘zgartira olmaydi

❌ Permission bera olmaydi


---

# 5.3 TEACHER


Teacher:


## Course

- Kurs yaratish
- Kurs tahrirlash


## Lesson

- Video yuklash
- Material joylash


## Exam

- Test yaratish
- Savollar qo‘shish


## Analytics

Ko‘rishi mumkin:

- Student natijalari
- Kurs statistikasi


Cheklov:

Teacher admin tizimiga kira olmaydi.


---

# 5.4 STUDENT


Student:


- Ro‘yxatdan o‘tish
- Profil yaratish
- Obuna olish
- Fan tanlash
- Kurs tanlash
- Video ko‘rish
- Test ishlash
- Natijani ko‘rish
- Reytingda qatnashish


---

# 5.5 OBSERVER


Observer faqat ko‘rish huquqiga ega.


Ko‘ra oladi:

- Statistikalar
- Hisobotlar
- Foydalanuvchilar soni
- Kurs natijalari


O‘zgartira olmaydi:

- Ma’lumotlar
- Sozlamalar
- Kontent


---

# 6. PLATFORM WORKFLOW


Visitor

↓

Landing Page

↓

Registration

↓

Login

↓

Subscription

↓

Student Dashboard

↓

Select Subject

↓

Select Course

↓

Watch Lesson

↓

Complete Exam

↓

Receive Score

↓

Earn XP

↓

Unlock Next Lesson

↓

Leaderboard


---

# 7. EDUCATION STRUCTURE


Platforma quyidagi tartibda ishlaydi:


Subject

↓

Course

↓

Module

↓

Lesson

↓

Video

↓

Test

↓

Result


Misol:


Matematika

↓

Algebra

↓

Kvadrat tenglama

↓

Video dars

↓

10 ta test

↓

Natija


---

# 8. EXAM SYSTEM


Har bir lesson uchun test mavjud.


Test sozlamalari:

Admin tomonidan boshqariladi.


## Default Settings:


Passing Score:

80%


Lekin bu qiymat kodda emas.


Database orqali boshqariladi.


---

# 9. TEST SETTINGS SYSTEM


Sozlash darajalari:


Global Platform Setting

↓

Course Setting

↓

Lesson Setting


Prioritet:


Lesson

eng yuqori.


Agar lesson sozlamasi bo‘lmasa:


Course ishlaydi.


Agar course bo‘lmasa:


Global ishlaydi.


Misol:


Platform:

80%


Matematika kursi:

85%


Kvadrat tenglama darsi:

90%


Natija:

Kvadrat tenglama → 90%

Boshqa matematika darslari → 85%

Boshqa fanlar → 80%


---

# 10. PLATFORM SETTINGS


Platform barcha muhim sozlamalarni database orqali boshqaradi.


Bo‘limlar:


## General

- Platform name
- Logo
- Contact
- Social links


## Learning

- Passing score
- Test questions count
- Retry limit
- Lesson unlock rules


## Payment

- Subscription price
- Currency
- Trial period


## Gamification

- XP values
- Level rules
- Badge rules


## Security

- Session settings
- Password rules


## SEO

- Meta title
- Description
- Sitemap


---

# 11. SUBSCRIPTION SYSTEM


Platform pullik model asosida ishlaydi.


Example:

Monthly subscription:

50 000 UZS


Subscription:


- Start date
- End date
- Status


Expired subscription:


- Lessons locked
- Exams locked


---

# 12. GAMIFICATION SYSTEM


Maqsad:

O‘quvchini motivatsiya qilish.


Tizim:


## XP

Beriladi:


Lesson completed

Exam completed

Daily activity


---

## Level


Example:


Level 1

Beginner


Level 10

Advanced


---

## Badge


Example:


First Test

100 Lessons Completed

Top Student


---

# 13. LEADERBOARD


Ranking system:


Hisoblanadi:


- XP
- Exam score
- Activity


Filtrlar:


- Global
- Region
- School
- Class
- Subject


---

# 14. FOUNDERS SYSTEM


Landing Page ichida Founder bo‘limi mavjud.


Founder ma’lumotlari:


- Photo
- Full name
- Position
- Biography
- Skills
- Experience
- Social links
- Display order


Super Admin:


- Add Founder
- Edit Founder
- Delete Founder


Default Founder:


Ozodbek Sadullayev

Founder

Backend Developer

AI Systems Developer


---

# 15. LANDING PAGE REQUIREMENTS


Login oldidan foydalanuvchi platformani tushunishi kerak.


Sections:


Hero

About Platform

Advantages

How It Works

Subjects

Teachers

Founders

Statistics

Reviews

Pricing

FAQ

Contact

Footer


---

# 16. AUDIT LOG SYSTEM


Har bir muhim harakat yoziladi.


Example:


User:

Admin


Action:

Deleted Course


Time:

2026-07-15


IP:

xxx


---

# 17. SOFT DELETE


Ma’lumotlar birdan o‘chirilmaydi.


Flow:


Delete

↓

Recycle Bin

↓

Restore

↓

Permanent Delete


---

# 18. FUTURE DEVELOPMENT


Platforma quyidagilarga tayyor bo‘lishi kerak:


- Telegram Bot
- AI Mentor
- Mobile App
- Parent Dashboard
- School Dashboard
- Live Classes
- Certificates
- AI Analytics


---

# 19. FINAL REQUIREMENTS


Platform must be:


Secure

Fast

Scalable

Maintainable

Professional


Architecture must support:


Thousands of students

Multiple teachers

Large course library

Long-term development


Never build a temporary solution.

Build a system that can become a national education platform.