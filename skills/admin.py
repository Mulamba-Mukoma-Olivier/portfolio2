from django.contrib import admin
from .models import Skill

@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'level', 'experience_years')
    list_filter = ('category', 'level')
    search_fields = ('name', 'description')
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'icon', 'level', 'category')
        }),
        ('Description', {
            'fields': ('description', 'experience_years', 'projects_count')
        }),
        ('Details', {
            'fields': ('key_features', 'use_cases', 'certifications', 'related_skills')
        }),
    )
