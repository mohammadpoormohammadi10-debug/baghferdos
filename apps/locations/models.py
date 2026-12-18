from django.db import models
from django.utils.text import slugify


class Location(models.Model):
    Location_Code = models.AutoField(primary_key=True, verbose_name="کد مکان")
    Location_Title = models.CharField(max_length=50, verbose_name="عنوان مکان")
    slug = models.SlugField(max_length=101, blank=True, verbose_name="اسلاگ")
    Description = models.TextField(verbose_name="توضیحات")
    Main_Photo = models.ImageField(
        upload_to='locations/', blank=True, null=True, verbose_name="عکس اصلی"
    )

    Visit_Day = models.DateField(null=True, blank=True, verbose_name="روز بازدید")
    Visit_Time = models.TimeField(null=True, blank=True, verbose_name="ساعت بازدید")
    Rules_and_Regulations = models.TextField(verbose_name="قوانین و مقررات")

    class Meta:
        verbose_name = "مکان"
        verbose_name_plural = "اماکن"

    def save(self, *args, **kwargs):
        if not self.slug and self.Location_Title:
            self.slug = slugify(self.Location_Title, allow_unicode=True)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.Location_Title


class Visitor(models.Model):
    class VisitorChoices(models.IntegerChoices):
        GENERAL = 1, 'عمومی'
        GROUP = 2, 'گروهی'
        STUDENT = 3, 'دانشجویی'
        FOREIGN = 4, 'خارجی'

    code = models.IntegerField(
        primary_key=True,
        choices=VisitorChoices.choices,
        verbose_name='کد نوع بازدیدکننده'
    )

    class Meta:
        verbose_name = "بازدیدکننده"
        verbose_name_plural = "بازدیدکنندگان"

    def __str__(self):
        return f"{self.get_code_display()} (کد {self.code})" #type: ignore


class Ticket(models.Model):
    Ticket_Code = models.AutoField(primary_key=True, verbose_name="کد بلیت")
    Visitor_Type_Code = models.ForeignKey(
        Visitor,
        on_delete=models.PROTECT,
        related_name='tickets',
        verbose_name="کد نوع بازدیدکننده"
    )
    Location_Code = models.ForeignKey(
        Location,
        on_delete=models.CASCADE,
        related_name='tickets',
        verbose_name="کد مکان"
    )
    Price_per_Person = models.PositiveIntegerField(verbose_name="قیمت به ازای هر فرد")

    class Meta:
        verbose_name = "بلیط"
        verbose_name_plural = "بلیط‌ها"
        unique_together = ('Visitor_Type_Code', 'Location_Code')

    def __str__(self):
        return (
            f"{self.Location_Code.Location_Title} | "
            f"{self.Visitor_Type_Code.get_code_display()} | " #type: ignore
            f"{self.Price_per_Person} تومان"
        )