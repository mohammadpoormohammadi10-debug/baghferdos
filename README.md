# 🌿 پروژه باغ فردوس (Bagh Ferdos)

وب‌اپلیکیشن جنگو (Django) شامل سیستم ثبت‌نام، ورود با OTP، بازیابی رمز عبور با ایمیل، پروفایل کاربری و سبد خرید.

## ✨ امکانات پروژه

- ثبت‌نام کاربران با تایید شماره موبایل (OTP پیامکی)
- ورود با نام کاربری و رمز عبور
- ورود با رمز یکبار مصرف (OTP)
- بازیابی رمز عبور از طریق ایمیل (کد ۶ رقمی)
- تغییر رمز عبور
- پروفایل کاربری و مدیریت حساب
- سبد خرید و مدیریت سفارشات
- پنل ادمین جنگو برای مدیریت محصولات و کاربران

## 🛠 تکنولوژی‌های استفاده شده

- Backend: Python, Django
- Frontend: HTML5, CSS3, JavaScript, FontAwesome
- Database: MySQL
- Authentication: Django Auth + Custom OTP System

## 📂 ساختار پروژه

```text
baghferdos/
├── apps/               # اپلیکیشن‌های پروژه
├── baghferdos/         # تنظیمات اصلی پروژه (settings.py, urls.py)
├── media/              # فایل‌های آپلودی کاربران و تصاویر
├── static/             # فایل‌های استاتیک (CSS, JS)
├── templates/          # قالب‌های HTML
├── manage.py
├── requirements.txt
├── .env.example
└── README.md
```

## 🚀 راه‌اندازی پروژه در سیستم لوکال

### ۱. کلون کردن مخزن

```bash
git clone https://github.com/mohammadpoormohammadi10-debug/baghferdos.git
cd baghferdos
```

### ۲. ساخت و فعال‌سازی محیط مجازی

ساخت محیط مجازی:
```bash
python -m venv venv
```

فعال‌سازی در ویندوز (CMD):
```bash
venv\Scripts\activate
```

فعال‌سازی در ویندوز (PowerShell):
```powershell
.\venv\Scripts\activate
```

فعال‌سازی در مک / لینوکس:
```bash
source venv/bin/activate
```

### ۳. نصب پکیج‌ها

```bash
pip install -r requirements.txt
```

### ۴. تنظیم فایل محیطی .env

فایل نمونه را کپی کرده و نام آن را به .env تغییر دهید:

```bash
cp .env.example .env
```

*(در ویندوز می‌توانید فایل .env.example را کپی کرده و نام آن را به .env تغییر دهید)*

سپس مقادیر داخل فایل .env را ویرایش کنید:

```env
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost
```

### ۵. اجرای مایگریشن‌ها و اجرای سرور

```bash
python manage.py migrate
python manage.py runserver
```

سپس در مرورگر به آدرس زیر بروید:

```text
http://127.0.0.1:8000/
```

## 📞 ارتباط با من

- GitHub: [mohammadpoormohammadi10-debug](https://github.com/mohammadpoormohammadi10-debug)
- Email: mohammadpoormohammadi10@gmail.com