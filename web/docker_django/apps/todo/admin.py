from django.contrib import admin
from .models import Item


@admin.register(Item)
class ItemAdmin(admin.ModelAdmin):
    list_display = ("text", "date_posted")
    search_fields = ("text",)
    list_filter = ("date_posted",)