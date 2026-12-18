from django.contrib import admin
from unfold_farsi.admin import ModelAdmin, TabularInline

from .models import (
    Workshop_Status,
    Workshop,
    Workshop_Image_Gallery,
)


class WorkshopImageInline(TabularInline):
    model = Workshop_Image_Gallery
    extra = 1
    show_change_link = True


@admin.register(Workshop_Status)
class WorkshopStatusAdmin(ModelAdmin):

    list_display = (
        'Workshop_Status_code',
    )

    ordering = ('Workshop_Status_code',)


@admin.register(Workshop)
class WorkshopAdmin(ModelAdmin):

    list_display = (
        'Workshop_Code',
        'Workshop_Title',
        'Workshop_Date_and_Time',
        'Workshop_Status_Code',
        'Instructor_Full_Name',
        'Venue',
        'Number_Of_Views',
    )

    list_filter = (
        'Workshop_Status_Code',
        'Workshop_Date_and_Time',
        'Venue',
    )

    search_fields = (
        'Workshop_Title',
        'Instructor_Full_Name',
        'Venue',
        'Description',
    )

    ordering = ('-Workshop_Date_and_Time',)

    readonly_fields = (
        'Workshop_Code',
        'Registration_Date',
        'Number_Of_Views',
    )

    prepopulated_fields = {
        'slug': ('Workshop_Title',),
    }

    inlines = [
        WorkshopImageInline,
    ]

    fieldsets = (
        ('اطلاعات کارگاه', {
            'fields': (
                'Workshop_Title',
                'slug',
                'Instructor_Full_Name',
                'Description',
                'Venue',
            )
        }),
        ('زمان و وضعیت', {
            'fields': (
                'Workshop_Date_and_Time',
                'Workshop_Status_Code',
                'Registration_Date',
            )
        }),
        ('گزارش کارگاه', {
            'fields': (
                'Workshop_Report_Text',
            )
        }),
        ('آمار', {
            'fields': (
                'Number_Of_Views',
                'Workshop_Code',
            ),
            'classes': ('collapse',),
        }),
    )


@admin.register(Workshop_Image_Gallery)
class WorkshopImageGalleryAdmin(ModelAdmin):

    list_display = (
        'Image_Code',
        'Image_Name',
        'Workshop_Code',
    )

    search_fields = (
        'Image_Name',
        'Workshop_Code__Workshop_Title',
    )

    ordering = ('Image_Code',)