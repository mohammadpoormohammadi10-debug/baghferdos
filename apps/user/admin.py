from django.contrib import admin
from unfold_farsi.admin import ModelAdmin
from .models import Profile, PhoneOTP, PasswordResetOTP


@admin.register(Profile)
class ProfileAdmin(ModelAdmin):

    list_display = (
        'user',
        'mobile',
    )

    search_fields = (
        'user__username',
        'user__email',
        'mobile',
    )

    ordering = ('user__username',)


@admin.register(PhoneOTP)
class PhoneOTPAdmin(ModelAdmin):

    list_display = (
        'mobile',
        'code',
        'full_name',
        'purpose',
        'is_used',
        'created_at',
    )

    list_filter = (
        'purpose',
        'is_used',
        'created_at',
    )

    search_fields = (
        'mobile',
        'code',
        'full_name',
    )

    ordering = ('-created_at',)

    readonly_fields = ('created_at',)


@admin.register(PasswordResetOTP)
class PasswordResetOTPAdmin(ModelAdmin):

    list_display = (
        'email',
        'code',
        'is_used',
        'created_at',
    )

    list_filter = (
        'is_used',
        'created_at',
    )

    search_fields = (
        'email',
        'code',
    )

    ordering = ('-created_at',)

    readonly_fields = ('created_at',)