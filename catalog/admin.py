from django.contrib import admin
from django.contrib import admin
from .models import Category, Product

# Register your models here.
admin.site.register(Category)

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name','price','stock','category','is_active')
    list_filter = ('is_active','category')
    search_fields = ('name',)
    list_editable = ('price', 'stock', 'category', 'is_active')
    prepopulated_fields = {'slug':('name',)}