# accounts/subscription_views.py
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Subscription
from datetime import datetime, timedelta


@login_required
def subscription_view(request):
    """View and manage subscription"""
    subscription = request.user.subscription

    # Calculate features for each tier
    tiers = {
        'free': {
            'name': 'Free',
            'price': '$0',
            'icon': '🆓',
            'features': [
                'Add unlimited pets',
                'Basic pet information',
                'Pet profile management',
                'View appointments',
            ]
        },
        'plus': {
            'name': 'Plus',
            'price': '$9.99/month',
            'icon': '⭐',
            'features': [
                'Everything in Free',
                'Book appointments',
                'Appointment reminders',
                'Find vets near you',
                'Find pet shops near you',
                'Priority support',
            ]
        },
        'premium': {
            'name': 'Premium',
            'price': '$19.99/month',
            'icon': '💎',
            'features': [
                'Everything in Plus',
                'Health records tracking',
                'Vaccination reminders',
                'Upload medical documents',
                'Advanced analytics',
                'Custom pet reports',
                'Premium support',
            ]
        }
    }

    context = {
        'subscription': subscription,
        'tiers': tiers,
        'current_tier': subscription.tier
    }

    return render(request, 'subscription.html', context)


@login_required
def upgrade_subscription(request, tier):
    """Upgrade user subscription (simplified for school project)"""
    if request.method == 'POST':
        subscription = request.user.subscription

        # Validate tier
        valid_tiers = ['free', 'plus', 'premium']
        if tier not in valid_tiers:
            messages.error(request, 'Invalid subscription tier!')
            return redirect('subscription')

        # Don't allow downgrade to free or same tier
        tier_order = {'free': 0, 'plus': 1, 'premium': 2}
        current_tier_order = tier_order.get(subscription.tier, 0)
        new_tier_order = tier_order.get(tier, 0)

        if new_tier_order <= current_tier_order:
            messages.warning(request, 'You can only upgrade to a higher tier!')
            return redirect('subscription')

        # Update subscription (in real app, this would involve payment processing)
        subscription.tier = tier
        subscription.start_date = datetime.now().date()
        subscription.end_date = datetime.now().date() + timedelta(days=30)
        subscription.is_active = True
        subscription.save()

        tier_names = {'plus': 'Plus', 'premium': 'Premium'}
        messages.success(request, f'Successfully upgraded to {tier_names[tier]} tier! 🎉')
        return redirect('profile')

    return redirect('subscription')


@login_required
def cancel_subscription(request):
    """Cancel subscription (downgrade to free)"""
    if request.method == 'POST':
        subscription = request.user.subscription

        if subscription.tier == 'free':
            messages.info(request, 'You are already on the Free tier.')
            return redirect('subscription')

        # Downgrade to free
        old_tier = subscription.get_tier_display()
        subscription.tier = 'free'
        subscription.end_date = None
        subscription.auto_renew = False
        subscription.save()

        messages.info(request, f'Your {old_tier} subscription has been cancelled. You are now on the Free tier.')
        return redirect('subscription')

    return redirect('subscription')