from django.contrib import admin
from .models import Skill

@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'difficulty_level', 'user', 'created_at']
    list_filter = ['difficulty_level', 'category', 'created_at']
    search_fields = ['name', 'category', 'user__username']
    readonly_fields = ['created_at', 'updated_at']
