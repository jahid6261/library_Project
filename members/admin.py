from django.contrib import admin
from .models import Cart,CartItem

@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = ['id','member']

# Register your models here.

admin.site.register(CartItem)