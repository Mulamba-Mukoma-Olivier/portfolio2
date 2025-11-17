from django.contrib import admin
from .models import Project

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'status', 'github_url', 'demo_url')
    list_filter = ('status',)
    search_fields = ('title', 'description')
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'description', 'image', 'status')
        }),
        ('URLs', {
            'fields': ('github_url', 'demo_url')
        }),
        ('Technical Details', {
            'fields': ('technologies', 'features', 'full_description', 'challenges', 'learnings')
        }),
    )
