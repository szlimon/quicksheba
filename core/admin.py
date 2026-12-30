from django.contrib import admin

from .models import Booking, ContactMessage, Customer, Service


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ['service_name', 'category', 'base_price']
    list_filter = ['category']
    search_fields = ['service_name']


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'created_at']
    search_fields = ['name', 'email']
    readonly_fields = ['created_at']


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ['name', 'phone']
    search_fields = ['name', 'phone']


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ['booking_id', 'service', 'customer', 'booking_date', 'time_slot', 'status']
    list_editable = ['status']
    list_filter = ['status', 'booking_date']
    search_fields = ['customer__name', 'customer__phone']
    list_select_related = ['service', 'customer']
