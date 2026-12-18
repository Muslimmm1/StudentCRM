# 🎓 Student Management CRM & Code Quality Tahlili

Ushbu loyiha ikki qismdan iborat:
1. **Student Management CRM (`main.py`, `index.html`)** — FastAPI va SQLite asosida qurilgan talabalar va to'lovlarni boshqarish tizimi.
2. **Amaliy topshiriq (`student_service.py`, `test_student_service.py`)** — Kod sifatini tahlil qilish, refaktoring va Pytest testlari.

---

## 1. Aniqlangan Code Smell'lar va Sifat Atributlari (ISO 25010)

| № | Aniqlangan muammo (Code Smell) | Ta'sir qiluvchi sifat atributi | Izoh |
|---|---|---|---|
| 1 | `print("Error")` va funksiyaning to'xtamasligi | **Reliability & Data Integrity** | Xato bo'lsa ham noto'g'ri ma'lumot ro'yxatga qo'shilib ketadi. |
| 2 | Bo'sh ro'yxatda `ZeroDivisionError` | **Fault Tolerance** | `calculate_average([])` chaqirilganda dastur qulab tushadi. |
| 3 | Global `students` ro'yxatiga bog'liqlik | **Maintainability & Testability** | Tashqi o'zgaruvchini o'zgartirish (Side effect) testlashni qiyinlashtiradi. |
| 4 | Validatsiya yo'qligi va Magic Number (`16`) | **Security & Readability** | Email formati tekshirilmagan, `16` raqami konstanta qilinmagan. |
| 5 | Takroriy `print` va qo'lda sikl yozish | **Maintainability** | Tayyor `sum()` funksiyasi o'rniga ortiqcha `for` sikli ishlatilgan. |

---

## 2. Pull Request (PR) uchun Reviewer Izohlari

* **💬 `add_student` xatolik boshqaruvi:** Xato yuz berganda `print('Error')` qilish dasturni to'xtatmaydi. Iltimos, `ValueError` ko'taring (raise).
* **💬 Magic number va validatsiya:** `16` sonini fayl tepasida `MIN_AGE = 16` konstantasi qilib e'lon qiling. Shuningdek, `name.strip()` va `email` formatini tekshirishni qo'shing.
* **💬 `calculate_average` optimizatsiyasi:** Bo'sh ro'yxat kelganda `ZeroDivisionError` oldini olish uchun tekshiruv qo'shing va `sum(scores) / len(scores)` dan foydalaning.

---

## 3. AI Tahlilini Mustaqil Tekshirish (Critical Review)

* **To'g'ri takliflar:** AI nolga bo'lish xatosini, `Exception` ishlatishni va global o'zgaruvchidan voz kechishni to'g'ri aniqladi.
* **Mustaqil tuzatishlar:** 
  1. AI `email` uchun murakkab Regex taklif qildi — kod o'qilishini murakkablashtirmaslik uchun oddiy `@` va `.` tekshiruvi tanlandi.
  2. AI bo'sh ro'yxatda `0` qaytarishni taklif qildi — ammo baholar yo'qligi `0` baho olish degani emas, shuning uchun `ValueError` qaytarish mantiqan to'g'ri deb topildi.
