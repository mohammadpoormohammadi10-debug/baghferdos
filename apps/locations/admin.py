from django.contrib import admin
from unfold_farsi.admin import ModelAdmin

from .models import Location, Visitor, Ticket


@admin.register(Location)
class LocationAdmin(ModelAdmin):

    list_display = (
        'Location_Code',
        'Location_Title',
        'Visit_Day',
        'Visit_Time',
    )

    search_fields = (
        'Location_Title',
        'Description',
    )

    list_filter = (
        'Visit_Day',
    )

    ordering = ('Location_Code',)

    readonly_fields = ('Location_Code',)

    fieldsets = (
        ('اطلاعات مکان', {
            'fields': (
                'Location_Title',
                'slug',
                'Description',
                'Main_Photo',
            )
        }),
        ('اطلاعات بازدید', {
            'fields': (
                'Visit_Day',
                'Visit_Time',
                'Rules_and_Regulations',
            )
        }),
        ('شناسه', {
            'fields': ('Location_Code',),
            'classes': ('collapse',),
        }),
    )


@admin.register(Visitor)
class VisitorAdmin(ModelAdmin):

    list_display = ('code',)
    ordering = ('code',)


@admin.register(Ticket)
class TicketAdmin(ModelAdmin):

    list_display = (
        'Ticket_Code',
        'Location_Code',
        'Visitor_Type_Code',
        'Price_per_Person',
    )

    list_filter = (
        'Location_Code',
        'Visitor_Type_Code',
    )

    search_fields = (
        'Location_Code__Location_Title',
    )

    ordering = ('Ticket_Code',)

    readonly_fields = ('Ticket_Code',)