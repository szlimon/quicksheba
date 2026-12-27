from django.contrib import admin

from .models import Service


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ['service_name', 'category', 'base_price']
    list_filter = ['category']
    search_fields = ['service_name']
