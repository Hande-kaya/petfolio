# accounts/admin.py
from django.contrib import admin
from .models import Subscription

@admin.register(Subscription)
class SubscriptionAdmin(admin.ModelAdmin):
    list_display = ['user', 'tier', 'is_active', 'start_date', 'end_date']
    list_filter = ['tier', 'is_active']
    search_fields = ['user__username', 'user__email']
    ordering = ['-start_date']