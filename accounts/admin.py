from django.contrib import admin
from .models import CustomUser

# Register your models here.
class CustomUserAdmin(admin.ModelAdmin):
    list_display = ['email', 'username', 'first_name', 'last_name', 'is_active', 'date_joined']
    list_display_links =['email', 'username', 'first_name', 'last_name']
    ordering = ('date_joined',)

admin.site.register(CustomUser, CustomUserAdmin)