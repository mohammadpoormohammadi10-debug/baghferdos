from io import BytesIO
from datetime import date, time, timedelta
from PIL import Image
from django.core.management.base import BaseCommand
from django.core.files.uploadedfile import SimpleUploadedFile
from django.contrib.auth.models import User
from apps.article.models import Article_Group, Author, Article
from apps.workshops.models import Workshop_Status, Workshop
from apps.locations.models import Location, Visitor, Ticket
from apps.memories.models import Memory
from apps.user.models import Profile


def make_image(name, color=(52, 152, 219), size=(400, 300)):
    """ساخت عکس ساده با PIL برای ImageField"""
    img = Image.new('RGB', size, color)
    buf = BytesIO()
    img.save(buf, format='PNG')
    buf.seek(0)
    return SimpleUploadedFile(name, buf.read(), content_type='image/png')


class Command(BaseCommand):
    help = 'پر کردن دیتابیس با داده‌های نمونه برای تست'

    def handle(self, *args, **kwargs):
        self.stdout.write(self.style.WARNING('شروع پر کردن دیتابیس...'))


        for code in [1, 2, 3]:
            Article_Group.objects.get_or_create(Article_Group_Code=code)


        for code in [1, 2, 3, 4]:
            Workshop_Status.objects.get_or_create(Workshop_Status_code=code)


        for code in [1, 2, 3, 4]:
            Visitor.objects.get_or_create(code=code)


        author, _ = Author.objects.get_or_create(
            Email='author1@example.com',
            defaults={
                'First_Name': 'علی',
                'Last_Name': 'رضایی',
                'Mobile_Number': '09120000001',
                'Status': True,
            }
        )


        articles_data = [
            (
                'تاریخ باغ فردوس', 1,
                'خلاصه‌ای از تاریخچه باغ فردوس در دوران قاجار',
                'باغ فردوس یکی از بناهای تاریخی تهران در دوران قاجار است که در محله تجریش قرار دارد.'
            ),
            (
                'سینمای ایران در باغ فردوس', 2,
                'نقش باغ فردوس در شکل‌گیری موزه سینمای ایران',
                'موزه سینمای ایران از سال ۱۳۸۱ در عمارت باغ فردوس آغاز به کار کرد.'
            ),
            (
                'کارگاه عکاسی در باغ', 3,
                'تجربه‌ای متفاوت از عکاسی در فضای تاریخی',
                'شرکت‌کنندگان در این کارگاه می‌توانند از فضای باغ، عمارت و درختان عکاسی کنند.'
            ),
        ]
        for i, (title, cat, abstract, body) in enumerate(articles_data, start=1):
            if not Article.objects.filter(Article_Title=title).exists():
                Article.objects.create(
                    Article_Category_Code_id=cat,
                    Article_Title=title,
                    Main_Image=make_image(f'article_{i}.png'),
                    Author_Code=author,
                    Abstract=abstract,
                    Main_Article_Text=body,
                    Keywords='باغ فردوس، تاریخ، سینما',
                    Status=True,
                    References='https://example.com',
                )


        location, created = Location.objects.get_or_create(
            Location_Title='باغ فردوس',
            defaults={
                'Description': 'باغ تاریخی فردوس در تجریش تهران، نمادی از پیوند تاریخ و هنر ایران زمین.',
                'Main_Photo': make_image('location_main.png', color=(46, 134, 193)),
                'Visit_Day': date(2024, 6, 1),
                'Visit_Time': time(9, 0),
                'Rules_and_Regulations': 'لطفاً از فضای سبز محافظت کنید و از ورود حیوانات خانگی خودداری نمایید.',
            }
        )


        ticket_prices = {1: 50000, 2: 40000, 3: 30000, 4: 100000}
        for visitor_code, price in ticket_prices.items():
            Ticket.objects.get_or_create(
                Visitor_Type_Code_id=visitor_code,
                Location_Code=location,
                defaults={'Price_per_Person': price}
            )

        workshops_data = [
            ('کارگاه عکاسی', 1, 'استاد علی رضایی',
             'آموزش عکاسی از فضای تاریخی باغ فردوس', 'باغ فردوس'),
            ('کارگاه خطاطی', 2, 'استاد محمد محمدی',
             'دوره مقدماتی خطاطی با قلم نی', 'کلاس شماره ۲'),
            ('کارگاه آشنایی با سینما', 3, 'استاد حسین حسینی',
             'مروری بر تاریخ سینمای ایران', 'سالن آمفی‌تئاتر'),
        ]
        for i, (title, status, teacher, desc, venue) in enumerate(workshops_data, start=1):
            if not Workshop.objects.filter(Workshop_Title=title).exists():
                Workshop.objects.create(
                    Workshop_Title=title,
                    slug=f'workshop-{i}',
                    Workshop_Date_and_Time=date.today() + timedelta(days=i * 7),
                    Workshop_Status_Code_id=status,
                    Instructor_Full_Name=teacher,
                    Description=desc,
                    Venue=venue,
                    Number_Of_Views=10 * i,
                )

        test_user, created = User.objects.get_or_create(
            username='testuser',
            defaults={'first_name': 'کاربر', 'last_name': 'تست'}
        )
        if created:
            test_user.set_password('123456')
            test_user.save()

        Profile.objects.get_or_create(
            user=test_user,
            defaults={'mobile': '09120000099'}
        )

        if not Memory.objects.filter(Memory_Text__contains='نمونه خاطره').exists():
            Memory.objects.create(
                User_Code=test_user,
                Memory_Date=date.today(),
                Memory_Text='این یک نمونه خاطره تستی از بازدید باغ فردوس است. فضای بسیار زیبا و آرام‌بخشی بود.',
                Main_Image=make_image('memory_1.png', color=(39, 174, 96)),
                Status=True,
            )

        self.stdout.write(self.style.SUCCESS('\n:white_check_mark: دیتابیس با موفقیت پر شد.'))