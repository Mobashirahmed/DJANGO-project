from django.contrib import admin
from .models import CoffeeItem

# Register your models here.

@admin.register(CoffeeItem)
class CoffeeItemAdmin(admin.ModelAdmin):
    list_display = ('name', 'type', 'flavor', 'price', 'is_available')
    list_filter = ('type', 'flavor', 'is_available')
    search_fields = ('name', 'description')