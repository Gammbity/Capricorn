# Capricorn
# Test API bilan ishlash (Python + Requests + Flask)

## Maqsad
Ushbu loyiha test API bilan HTTP orqali ishlashni ko‘rsatadi.  
Skript quyidagi ishlarni bajaradi:  
1. `POST` so‘rov orqali API ga xabar yuboradi va birinchi kod qismni oladi.  
2. API ikkinchi kod qismni siz ko‘rsatgan `webhook` URL ga yuboradi (Flask server qabul qiladi).  
3. Ikkala kod qismni birlashtiradi (`full_code`).  
4. `GET` so‘rov orqali API ga to‘liq kodni yuboradi va yakuniy xabarni oladi.

---

## Talablar
- Python 3.8+  
- Kutubxonalar:
  ```bash
  pip install requests flask

## Qo'shimcha sozlama
https://test.icorp.uz/interview.php bu linkdan so'rov qabul qilib olishim uchun menga global link kerak bo'ldi, global linkni vscode forward port orqali oldim va public qilib qo'ydim yuqoridagi link so'rov jo'nata olishi uchun va uni 'url' nomli o'zgaruvchiga o'zlashtirdim, forward port har bir device uchun unique boladi 

