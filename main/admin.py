from django.contrib import admin
from .models import CV, Experience, Education, Certification, Language, Contact

class ExperienceInline(admin.TabularInline):
    model = Experience
    extra = 0

class EducationInline(admin.TabularInline):
    model = Education
    extra = 0

class CertificationInline(admin.TabularInline):
    model = Certification
    extra = 0

class LanguageInline(admin.TabularInline):
    model = Language
    extra = 0

@admin.register(CV)
class CVAdmin(admin.ModelAdmin):
    list_display = ('name', 'title', 'email')
    search_fields = ('name', 'email')
    inlines = [ExperienceInline, EducationInline, CertificationInline, LanguageInline]

@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ('position', 'company', 'cv', 'period')
    list_filter = ('company',)
    search_fields = ('position', 'company')

@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = ('degree', 'school', 'cv', 'year')
    list_filter = ('school',)
    search_fields = ('degree', 'school')

@admin.register(Certification)
class CertificationAdmin(admin.ModelAdmin):
    list_display = ('name', 'issuer', 'cv', 'year')
    list_filter = ('issuer',)
    search_fields = ('name', 'issuer')

@admin.register(Language)
class LanguageAdmin(admin.ModelAdmin):
    list_display = ('name', 'level', 'cv')
    list_filter = ('level',)
    search_fields = ('name',)

@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'created_at', 'is_read')
    list_filter = ('is_read', 'created_at')
    search_fields = ('name', 'email', 'subject', 'message')
    readonly_fields = ('created_at',)
    list_editable = ('is_read',)
    date_hierarchy = 'created_at'
    
    fieldsets = (
        ('Informations de contact', {
            'fields': ('name', 'email', 'subject')
        }),
        ('Message', {
            'fields': ('message',)
        }),
        ('Statut', {
            'fields': ('is_read', 'created_at')
        }),
    )
    
    def has_add_permission(self, request):
        # Empêcher l'ajout manuel de messages depuis l'admin
        return False
