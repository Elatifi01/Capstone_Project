from django.contrib import admin
from .models import UserProfile

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ['username', 'email', 'date_joined']
    list_filter = ['date_joined', 'is_active']
    search_fields = ['username', 'email']
