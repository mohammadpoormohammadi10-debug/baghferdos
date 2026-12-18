from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from django.conf import settings
from django.utils import timezone
from django.utils.text import slugify
from django.db.models import F, Q


class Author(models.Model):
    Author_ID = models.AutoField(primary_key=True, verbose_name="کد نویسنده")
    First_Name = models.CharField(max_length=50, verbose_name="نام")
    Last_Name = models.CharField(max_length=50, verbose_name="نام خانوادگی")
    slug = models.SlugField(max_length=101, blank=True, verbose_name="اسلاگ")
    Email = models.EmailField(max_length=254, unique=True, verbose_name="ایمیل")
    Mobile_Number = models.CharField(max_length=11, unique=True, verbose_name="شماره موبایل")
    Status = models.BooleanField(default=True, verbose_name="وضعیت")

    class Meta:
        verbose_name = "نویسنده"
        verbose_name_plural = "نویسندگان"

    def save(self, *args, **kwargs):
        if not self.slug:
            full_name = f"{self.First_Name} {self.Last_Name}".strip()
            self.slug = slugify(full_name, allow_unicode=True)
        if self.Mobile_Number:
            m = str(self.Mobile_Number).strip().translate(str.maketrans('۰۱۲۳۴۵۶۷۸۹', '0123456789'))
            m = m.replace(' ', '').replace('-', '')
            if len(m) == 10 and m.startswith('9'):
                m = '0' + m
            self.Mobile_Number = m
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.First_Name} {self.Last_Name}"


class Article_Group(models.Model):
    class GroupChoices(models.IntegerChoices):
        Research = 1, 'پژوهشی'
        Scientific = 2, 'علمی'
        Educational = 3, 'آموزشی'

    Article_Group_Code = models.IntegerField(
        primary_key=True,
        choices=GroupChoices.choices,
        verbose_name="کد گروه مقاله"
    )

    class Meta:
        verbose_name = "گروه مقاله"
        verbose_name_plural = "گروه‌های مقاله"

    def __str__(self):
        return self.get_Article_Group_Code_display()  # type: ignore


class Article(models.Model):
    Article_Code = models.AutoField(primary_key=True, verbose_name="کد مقاله")
    Article_Category_Code = models.ForeignKey(
        "Article_Group",
        on_delete=models.CASCADE,
        related_name="articles",
        verbose_name="کد گروه مقاله"
    )
    Article_Title = models.CharField(max_length=200, verbose_name="عنوان مقاله")
    Main_Image = models.ImageField(upload_to='articles/covers/', verbose_name="تصویر اصلی")
    Author_Code = models.ForeignKey(
        "Author",
        on_delete=models.CASCADE,
        related_name="articles",
        verbose_name="کد نویسنده"
    )
    Abstract = models.TextField(verbose_name="متن خلاصه")
    Main_Article_Text = models.TextField(verbose_name="متن اصلی مقاله")
    Keywords = models.TextField(verbose_name="کلمات کلیدی مقاله")
    Registration_Date = models.DateField(auto_now_add=True, verbose_name="تاریخ ثبت")
    Publication_Date = models.DateField(default=timezone.now, editable=False, verbose_name="تاریخ انتشار")
    Last_Modified_Date = models.DateField(auto_now=True, verbose_name="تاریخ آخرین ویرایش")
    Status = models.BooleanField(default=False, verbose_name="وضعیت")
    File_Name = models.FileField(
        upload_to='articles/pdfs/',
        max_length=200,
        blank=True,
        null=True,
        verbose_name="فایل PDF"
    )
    View_Count = models.IntegerField(default=0, verbose_name="تعداد بازدید")
    References = models.URLField(max_length=200, blank=True, null=True, verbose_name="منابع")
    raters = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        through='Article_Rating',
        related_name='rated_articles',
        verbose_name="کاربران امتیازدهنده"
    )

    class Meta:
        verbose_name = "مقاله"
        verbose_name_plural = "مقالات"
        ordering = ['-Registration_Date']

    def increment_views(self):
        self.View_Count = F('View_Count') + 1
        self.save(update_fields=['View_Count'])

    def __str__(self):
        return self.Article_Title
class Article_Image_Gallery(models.Model):
    Image_Code = models.AutoField(primary_key=True, verbose_name="کد تصویر")
    Image_Name = models.CharField(max_length=100, verbose_name="نام تصویر")
    Article_Code = models.ForeignKey(
        "Article",
        on_delete=models.CASCADE,
        related_name="gallery_images",
        verbose_name="کد مقاله"
    )

    class Meta:
        verbose_name = "تصویر مقاله"
        verbose_name_plural = "گالری تصاویر مقالات"

    def __str__(self):
        return f"{self.Article_Code.Article_Title} - {self.Image_Name}"


class Article_Rating(models.Model):
    Points_Code = models.AutoField(primary_key=True, verbose_name="کد امتیاز")
    Article_Code = models.ForeignKey(
        "Article",
        on_delete=models.CASCADE,
        related_name="ratings",
        verbose_name="کد مقاله"
    )
    User_Code = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="article_ratings",
        verbose_name="کد کاربر"
    )
    Points_Value = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)],
        verbose_name="مقدار امتیاز (بین ۱ تا ۵)"
    )

    class Meta:
        verbose_name = "امتیاز مقاله"
        verbose_name_plural = "امتیازات مقالات"
        unique_together = ('Article_Code', 'User_Code')
        constraints = [
            models.CheckConstraint(
                condition=Q(Points_Value__gte=1) & Q(Points_Value__lte=5),
                name='check_rating_between_1_and_5'
            )
        ]

    def __str__(self):
        return f"{self.User_Code} -> {self.Article_Code} ({self.Points_Value})"