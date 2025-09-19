from django.contrib import admin
from .models import *
from django.contrib.auth.admin import UserAdmin

@admin.register(Category)
class CategoryPage(admin.ModelAdmin):
    list_display = ('name',)
    prepopulated_fields = {'slug': ('name',)}

@admin.register(Transport)
class TransportAdmin(admin.ModelAdmin):
    list_display = ('title', 'price')

@admin.register(House)
class HouseAdmin(admin.ModelAdmin):
    list_display = ('title', 'price')

@admin.register(Buyum)
class BuyumAdmin(admin.ModelAdmin):
    list_display = ('title', 'price')

@admin.register(Hayvon)
class HayvonAdmin(admin.ModelAdmin):
    list_display = ('title', 'price')

@admin.register(Xizmat)
class XizmatAdmin(admin.ModelAdmin):
    list_display = ('title', 'price')