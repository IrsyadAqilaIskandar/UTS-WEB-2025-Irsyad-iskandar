from django.contrib import admin
from .models import Booking

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('passenger_name', 'offer_id', 'price', 'created_at')
    readonly_fields = ('created_at',)
