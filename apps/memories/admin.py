from django.contrib import admin
from unfold_farsi.admin import ModelAdmin, TabularInline

from .models import Memory, Memory_Image_Gallery


class MemoryImageInline(TabularInline):
    model = Memory_Image_Gallery
    extra = 1
    show_change_link = True


@admin.register(Memory)
class MemoryAdmin(ModelAdmin):

    list_display = (
        'Memory_Code',
        'Title',
        'User_Code',
        'Memory_Date',
        'Date_of_Entry',
        'Status',
    )

    list_filter = (
        'Status',
        'Memory_Date',
        'Date_of_Entry',
    )

    search_fields = (
        'Title',
        'Memory_Text',
        'User_Code__username',
    )

    ordering = ('-Date_of_Entry',)

    list_editable = ('Status',)

    readonly_fields = (
        'Memory_Code',
        'Date_of_Entry',
    )

    inlines = [
        MemoryImageInline,
    ]

    fieldsets = (
        ('اطلاعات خاطره', {
            'fields': (
                'User_Code',
                'Title',
                'Memory_Date',
                'Memory_Text',
            )
        }),
        ('رسانه خاطره', {
            'fields': (
                'Main_Image',
                'Video_File',
            )
        }),
        ('وضعیت انتشار', {
            'fields': ('Status',)
        }),
        ('اطلاعات ثبت', {
            'fields': (
                'Memory_Code',
                'Date_of_Entry',
            ),
            'classes': ('collapse',),
        }),
    )


@admin.register(Memory_Image_Gallery)
class MemoryImageGalleryAdmin(ModelAdmin):

    list_display = (
        'Image_Code',
        'Image_Name',
        'Memory_Code',
    )

    search_fields = (
        'Image_Name',
        'Memory_Code__Title',
    )

    ordering = ('Image_Code',)