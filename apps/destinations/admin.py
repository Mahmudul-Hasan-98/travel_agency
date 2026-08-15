from django.contrib import admin
from .models import Destination

@admin.register(Destination)
class DestinationAdmin(admin.ModelAdmin):
    list_display = ('name', 'country', 'best_season', 'estimated_cost', 'created_date')
    search_fields = ('name', 'country')