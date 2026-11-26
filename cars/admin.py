from django.contrib import admin
from .models import Car, Rental, City

@admin.register(City)
class CityAdmin(admin.ModelAdmin):
    list_display = ('name',)

@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    list_display = ('brand', 'model', 'year', 'city', 'daily_price', 'status')
    list_filter = ('status', 'brand', 'city')
    search_fields = ('brand', 'model')

@admin.register(Rental)
class RentalAdmin(admin.ModelAdmin):
    list_display = ('car', 'user', 'start_date', 'end_date', 'total_price', 'status')
    list_filter = ('status', 'start_date')
    search_fields = ('car__brand', 'car__model', 'user__username')