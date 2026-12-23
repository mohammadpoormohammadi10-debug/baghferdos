from django.db import models


class Message(models.Model):
    Message_Code = models.AutoField(primary_key=True, verbose_name="کد پیغام")
    Full_Name = models.CharField(max_length=150, verbose_name="نام و نام خانوادگی")
    Email = models.EmailField(verbose_name="آدرس ایمیل")
    Subject = models.CharField(max_length=200, verbose_name="موضوع پیغام")
    Message_Text = models.TextField(verbose_name="متن پیغام")
    Created_At = models.DateTimeField(auto_now_add=True, verbose_name="تاریخ ثبت پیغام")
    Is_Seen = models.BooleanField(default=False, verbose_name="وضعیت مشاهده (دیده شده)")

    class Meta:
        verbose_name = "پیغام تماس با ما"
        verbose_name_plural = "پیغام‌های تماس با ما"
        ordering = ['-Created_At']

    def __str__(self):
        status = "دیده شده" if self.Is_Seen else "دیده نشده"
        return f"{self.Full_Name} - {self.Subject} ({status})"


class GardenHistory(models.Model):
    History_Code = models.AutoField(primary_key=True, verbose_name="کد تاریخچه")
    Title = models.CharField(max_length=150, verbose_name="عنوان دوره/بخش")
    Period = models.CharField(max_length=100, blank=True, null=True, verbose_name="دوره زمانی")
    Description = models.TextField(verbose_name="متن تاریخچه")
    Image = models.ImageField(upload_to='history/', blank=True, null=True, verbose_name="تصویر")
    Order = models.PositiveIntegerField(default=0, verbose_name="ترتیب نمایش")
    Is_Active = models.BooleanField(default=True, verbose_name="فعال / نمایش داده شود")
    Created_At = models.DateTimeField(auto_now_add=True, verbose_name="تاریخ ثبت")

    class Meta:
        verbose_name = "تاریخچه باغ"
        verbose_name_plural = "تاریخچه‌های باغ"
        ordering = ['Order', 'History_Code']

    def __str__(self):
        return self.Title