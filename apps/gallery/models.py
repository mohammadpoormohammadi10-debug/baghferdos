from django.db import models



class Locations_Image_Gallery(models.Model):
    Image_Gallery_Code = models.AutoField(primary_key=True, verbose_name="کد گالری تصاویر")
    Date_of_Photography = models.DateField(
        "تاریخ تصویربرداری", null=True, blank=True
    )
    Location_Code = models.ForeignKey(
        'locations.Location',
        on_delete=models.CASCADE,
        related_name='gallery_images',
        verbose_name="کد مکان"
    )


    Image_Name = models.CharField(
        max_length=100,
        blank=True,
        null=True,
        verbose_name="نام تصویر"
    )
    Image_File = models.ImageField(
        upload_to='gallery/',
        max_length=200,
        blank=True,
        null=True,
        verbose_name="فایل تصویر"
    )

    Video_Name = models.CharField(
        max_length=100,
        blank=True,
        null=True,
        verbose_name="نام ویدیو"
    )
    Video_File = models.FileField(
        upload_to='videos/',
        max_length=500,
        blank=True,
        null=True,
        verbose_name="فایل ویدیو"
    )

    Caption_Text = models.CharField(
        max_length=255,
        blank=True,
        null=True,
        verbose_name="متن عنوان"
    )
    Parent_Code = models.ForeignKey(
        'self',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='sub_images',
        verbose_name="کد والد"
    )

    class Meta:
        verbose_name = "گالری تصاویر و ویدیو مکان"
        verbose_name_plural = "گالری تصاویر و ویدیو مکان‌ها"

    def save(self, *args, **kwargs):
        if not self.Image_Name and self.Image_File:
            self.Image_Name = str(self.Image_File.name).split('/')[-1]
        if not self.Video_Name and self.Video_File:
            self.Video_Name = str(self.Video_File.name).split('/')[-1]
        super().save(*args, **kwargs)

    def __str__(self):
        name = self.Image_Name or self.Video_Name or "بدون نام"
        return f"{self.Image_Gallery_Code} - {name}"