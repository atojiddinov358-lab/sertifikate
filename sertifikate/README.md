# Sertifikate

Oddiy Django loyiha. Userlar va ularning telefon raqamlari.

## Nima qiladi

- Userlarni ko'rsatadi
- User qo'shadi
- Userni o'zgartiradi
- Userni o'chiradi
- Userga telefon raqam qo'shadi va o'chiradi
- Ism bo'yicha qidiradi

## Ishga tushirish

1. Django o'rnating:

        pip install django

2. Loyiha papkasiga kiring:

        cd sertifikate

3. Serverni yoqing:

        python manage.py runserver

4. Brauzerda oching:

        http://127.0.0.1:8000/

## Papkalar

- `config/` - loyiha sozlamalari
- `main/models.py` - Users va Phonenumber jadvallari
- `main/views.py` - hamma funksiyalar
- `main/urls.py` - manzillar
- `main/templates/` - html fayllar
- `db.sqlite3` - ma'lumotlar bazasi

## Admin panel

Admin yaratish:

    python manage.py createsuperuser

Keyin `http://127.0.0.1:8000/admin/` ga kiring.
