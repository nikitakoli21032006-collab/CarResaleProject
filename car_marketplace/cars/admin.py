from django.contrib import admin
from .models import Brand, Car, CarImage

class CarImageInline(admin.TabularInline):
    model = CarImage
    extra = 3 # Ek baar me 3 photos upload karne ka option aayega

class CarAdmin(admin.ModelAdmin):
    list_display = ('car_model', 'brand', 'year', 'price', 'status')
    list_filter = ('brand', 'fuel_type', 'transmission', 'status')
    search_fields = ('car_model', 'description')
    inlines = [CarImageInline]

admin.site.register(Brand)
admin.site.register(Car, CarAdmin)