from django.contrib import admin
from .models import Booking

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'package', 'travel_date', 'number_of_travelers', 'total_price', 'status')
    list_filter = ('status', 'travel_date')
    search_fields = ('full_name', 'email', 'package__package_name')
    list_editable = ('status',)