from django.contrib import admin
from .models import Doctor


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    """Admin interface for Doctor model"""
    
    list_display = ['full_name', 'specialty', 'license_number', 'experience_years', 'is_available', 'created_at']
    list_filter = ['specialty', 'is_available', 'created_at']
    search_fields = ['user__username', 'user__first_name', 'user__last_name', 'license_number']
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('User Information', {
            'fields': ('user',)
        }),
        ('Professional Information', {
            'fields': ('specialty', 'license_number', 'qualification', 'experience_years')
        }),
        ('Contact & Availability', {
            'fields': ('phone_number', 'is_available', 'consultation_fee')
        }),
        ('Additional Information', {
            'fields': ('bio',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
