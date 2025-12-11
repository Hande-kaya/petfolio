# accounts/subscription_urls.py
from django.urls import path
from .subscription_views import (
    subscription_view,
    upgrade_subscription,
    cancel_subscription
)

urlpatterns = [
    path('subscription/', subscription_view, name='subscription'),
    path('subscription/upgrade/<str:tier>/', upgrade_subscription, name='upgrade_subscription'),
    path('subscription/cancel/', cancel_subscription, name='cancel_subscription'),
]