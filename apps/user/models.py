from django.conf import settings
from django.db import models


class Profile(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='profile',
        verbose_name="کاربر"
    )
    mobile = models.CharField(max_length=11, unique=True, verbose_name="شماره موبایل")

    class Meta:
        verbose_name = "پروفایل کاربر"
        verbose_name_plural = "پروفایل کاربران"

    def __str__(self):
        return f"{self.user.username} - {self.mobile}"


class PhoneOTP(models.Model):
    PURPOSE_CHOICES = (
        ('login', 'ورود/ثبت‌نام سریع'),
        ('register', 'تایید ثبت‌نام'),
    )
    mobile = models.CharField(max_length=11, verbose_name="شماره موبایل")
    code = models.CharField(max_length=6, verbose_name="کد تایید")
    full_name = models.CharField(max_length=100, blank=True, null=True, verbose_name="نام و نام خانوادگی")
    purpose = models.CharField(max_length=20, choices=PURPOSE_CHOICES, default='login', verbose_name="کاربرد")
    is_used = models.BooleanField(default=False, verbose_name="استفاده شده")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="زمان ایجاد")

    class Meta:
        verbose_name = "کد پیامکی"
        verbose_name_plural = "کدهای پیامکی"
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.mobile} - {self.code}"


class PasswordResetOTP(models.Model):
    email = models.EmailField(verbose_name="ایمیل")
    code = models.CharField(max_length=6, verbose_name="کد بازیابی")
    is_used = models.BooleanField(default=False, verbose_name="استفاده شده")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="زمان ایجاد")

    class Meta:
        verbose_name = "کد بازیابی رمز"
        verbose_name_plural = "کدهای بازیابی رمز"
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.email} - {self.code}"