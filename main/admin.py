from django.contrib import admin
from .models import GasStation, Terminal, Review

@admin.register(GasStation)
class GasStationAdmin(admin.ModelAdmin):
    list_display = ('name', 'code', 'location')
    search_fields = ('name', 'code')

@admin.register(Terminal)
class TerminalAdmin(admin.ModelAdmin):
    list_display = ('terminal_id', 'gas_station', 'description')
    search_fields = ('terminal_id', 'gas_station__name')
    list_filter = ('gas_station',)

@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('terminal', 'rating', 'created_at')
    list_filter = ('rating', 'created_at')
    search_fields = ('terminal__terminal_id',)
    readonly_fields = ('created_at',)
