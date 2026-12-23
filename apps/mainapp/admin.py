from django.contrib import admin
from .models import Message, GardenHistory


@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ('Full_Name', 'Email', 'Subject', 'Created_At', 'Is_Seen')
    list_filter = ('Is_Seen', 'Created_At')
    search_fields = ('Full_Name', 'Email', 'Subject', 'Message_Text')
    list_editable = ('Is_Seen',)


@admin.register(GardenHistory)
class GardenHistoryAdmin(admin.ModelAdmin):
    list_display = ('Title', 'Period', 'Order', 'Is_Active', 'Created_At')
    list_filter = ('Is_Active', 'Period')
    search_fields = ('Title', 'Description')
    list_editable = ('Order', 'Is_Active')