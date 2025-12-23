# clinics/admin.py
from django.contrib import admin
from .models import Clinic, Appointment


@admin.register(Clinic)
class ClinicAdmin(admin.ModelAdmin):
    list_display = ['name', 'clinic_type', 'il', 'ilce', 'mahalle', 'phone', 'is_active']
    list_filter = ['clinic_type', 'il', 'ilce', 'is_active']
    search_fields = ['name', 'address', 'il', 'ilce', 'mahalle']
    ordering = ['il', 'ilce', 'name']
    list_editable = ['is_active']

    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'clinic_type', 'phone', 'address')
        }),
        ('Location', {
            'fields': ('il', 'ilce', 'mahalle', 'latitude', 'longitude')
        }),
        ('Status', {
            'fields': ('is_active',)
        }),
    )


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ['pet', 'clinic', 'date', 'time', 'status', 'owner', 'created_at']
    list_filter = ['status', 'date', 'purpose']
    search_fields = ['pet__name', 'clinic__name', 'owner__username']
    ordering = ['-date', '-time']

    fieldsets = (
        ('Appointment Details', {
            'fields': ('owner', 'pet', 'clinic')
        }),
        ('Schedule', {
            'fields': ('date', 'time', 'purpose', 'status')
        }),
        ('Additional Information', {
            'fields': ('notes',)
        }),
    )

    def get_queryset(self, request):
        qs = super().get_queryset(request)
        return qs.select_related('pet', 'clinic', 'owner')
