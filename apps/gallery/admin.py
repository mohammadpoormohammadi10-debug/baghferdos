from django.contrib import admin
from unfold_farsi.admin import ModelAdmin

from .models import Locations_Image_Gallery


@admin.register(Locations_Image_Gallery)
class GalleryAdmin(ModelAdmin):

    list_display = (
        'Image_Gallery_Code',
        'Location_Code',
        'Image_Name',
        'Video_Name',
        'Date_of_Photography',
    )

    list_filter = (
        'Location_Code',
        'Date_of_Photography',
    )

    search_fields = (
        'Image_Name',
        'Video_Name',
        'Caption_Text',
        'Location_Code__Location_Title',
    )

    ordering = ('-Image_Gallery_Code',)

    readonly_fields = ('Image_Gallery_Code',)

    list_per_page = 20

    fieldsets = (
        ('اطلاعات مکان', {
            'fields': (
                'Location_Code',
                'Parent_Code',
                'Date_of_Photography',
            )
        }),
        ('تصاویر', {
            'fields': (
                'Image_Name',
                'Image_File',
            )
        }),
        ('ویدیوها', {
            'fields': (
                'Video_Name',
                'Video_File',
            )
        }),
        ('توضیحات', {
            'fields': ('Caption_Text',)
        }),
    )