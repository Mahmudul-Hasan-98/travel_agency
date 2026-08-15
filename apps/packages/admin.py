from django.contrib import admin
from .models import TourPackage

@admin.register(TourPackage)
class TourPackageAdmin(admin.ModelAdmin):
    list_display = ('package_name', 'destination', 'price', 'duration', 'is_featured')
    list_filter = ('is_featured', 'destination')
    search_fields = ('package_name', 'description')