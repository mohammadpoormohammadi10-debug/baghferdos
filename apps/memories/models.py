from django.conf import settings
from django.db import models


class Memory(models.Model):
    Memory_Code = models.AutoField(primary_key=True, verbose_name="کد خاطره")
    User_Code = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        verbose_name="کد کاربر"
    )
    Title = models.CharField(max_length=200, default='', verbose_name="عنوان خاطره")
    Memory_Date = models.DateField(verbose_name="تاریخ خاطره")
    Date_of_Entry = models.DateField(auto_now_add=True, verbose_name="تاریخ ثبت خاطره")
    Memory_Text = models.TextField(verbose_name="متن خاطره")
    Main_Image = models.ImageField(
        upload_to='memories/images/',
        blank=True,
        null=True,
        verbose_name="تصویر اصلی خاطره"
    )
    Video_File = models.FileField(
        upload_to='memories/videos/',
        blank=True,
        null=True,
        verbose_name="فیلم خاطره"
    )
    Status = models.BooleanField(default=False, verbose_name="وضعیت (تایید شده)")

    class Meta:
        verbose_name = "خاطره"
        verbose_name_plural = "خاطرات"
        ordering = ['-Date_of_Entry']

    def __str__(self):
        return f"{self.Memory_Code} - {self.Title} - {self.User_Code}"


class Memory_Image_Gallery(models.Model):
    Image_Code = models.AutoField(primary_key=True, verbose_name="کد تصویر")
    Image_Name = models.CharField(max_length=100, verbose_name="نام تصویر")
    Memory_Code = models.ForeignKey(
        Memory,
        on_delete=models.CASCADE,
        related_name='gallery_images',
        verbose_name="کد خاطره"
    )

    class Meta:
        verbose_name = "تصویر خاطره"
        verbose_name_plural = "گالری تصاویر خاطرات"

    def __str__(self):
        return f"{self.Image_Code} - {self.Image_Name} - {self.Memory_Code}"