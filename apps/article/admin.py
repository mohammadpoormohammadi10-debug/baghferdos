from django.contrib import admin
from unfold_farsi.admin import ModelAdmin, TabularInline

from .models import (
    Author,
    Article_Group,
    Article,
    Article_Image_Gallery,
    Article_Rating,
)


class ArticleImageInline(TabularInline):
    model = Article_Image_Gallery
    extra = 1
    show_change_link = True


class ArticleRatingInline(TabularInline):
    model = Article_Rating
    extra = 0
    show_change_link = True


@admin.register(Author)
class AuthorAdmin(ModelAdmin):
    list_display = (
        'Author_ID',
        'First_Name',
        'Last_Name',
        'Email',
        'Mobile_Number',
        'Status',
    )
    list_filter = ('Status',)
    search_fields = (
        'First_Name',
        'Last_Name',
        'Email',
        'Mobile_Number',
    )
    ordering = ('Author_ID',)
    list_editable = ('Status',)
    readonly_fields = ('Author_ID',)


@admin.register(Article_Group)
class ArticleGroupAdmin(ModelAdmin):
    list_display = ('Article_Group_Code',)
    list_filter = ('Article_Group_Code',)
    ordering = ('Article_Group_Code',)


@admin.register(Article)
class ArticleAdmin(ModelAdmin):
    list_display = (
        'Article_Code',
        'Article_Title',
        'Author_Code',
        'Article_Category_Code',
        'Publication_Date',
        'View_Count',
        'Status',
    )

    list_filter = (
        'Status',
        'Article_Category_Code',
        'Author_Code',
        'Publication_Date',
    )

    search_fields = (
        'Article_Title',
        'Abstract',
        'Keywords',
        'Author_Code__First_Name',
        'Author_Code__Last_Name',
    )

    ordering = ('-Registration_Date',)

    list_editable = ('Status',)

    readonly_fields = (
        'Article_Code',
        'Registration_Date',
        'Publication_Date',
        'Last_Modified_Date',
        'View_Count',
    )

    inlines = [
        ArticleImageInline,
        ArticleRatingInline,
    ]

    fieldsets = (
        ('اطلاعات اصلی مقاله', {
            'fields': (
                'Article_Title',
                'Article_Category_Code',
                'Author_Code',
                'Main_Image',
                'Abstract',
                'Main_Article_Text',
                'Keywords',
            )
        }),
        ('اطلاعات انتشار', {
            'fields': (
                'Status',
                'Registration_Date',
                'Publication_Date',
                'Last_Modified_Date',
            )
        }),
        ('اطلاعات تکمیلی', {
            'fields': (
                'File_Name',
                'References',
                'View_Count',
            )
        }),
        ('شناسه مقاله', {
            'fields': ('Article_Code',),
            'classes': ('collapse',),
        }),
    )


@admin.register(Article_Image_Gallery)
class ArticleImageGalleryAdmin(ModelAdmin):
    list_display = (
        'Image_Code',
        'Image_Name',
        'Article_Code',
    )
    search_fields = (
        'Image_Name',
        'Article_Code__Article_Title',
    )
    list_filter = ('Article_Code',)
    ordering = ('Image_Code',)


@admin.register(Article_Rating)
class ArticleRatingAdmin(ModelAdmin):
    list_display = (
        'Points_Code',
        'Article_Code',
        'User_Code',
        'Points_Value',
    )
    list_filter = ('Points_Value',)
    search_fields = (
        'Article_Code__Article_Title',
        'User_Code__username',
    )
    ordering = ('-Points_Code',)