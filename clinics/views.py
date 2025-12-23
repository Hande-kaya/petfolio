# clinics/views.py
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from datetime import datetime, date
from .models import Appointment, Clinic
from pets.models import Pet


@login_required
def appointments_view(request):
    """View all appointments (upcoming and past)"""
    appointments = Appointment.objects.filter(owner=request.user).select_related('clinic', 'pet')

    # Separate upcoming and past appointments
    upcoming = appointments.filter(status='scheduled', date__gte=date.today())
    past = appointments.filter(status__in=['completed', 'cancelled']) | appointments.filter(date__lt=date.today())

    context = {
        'appointments': appointments,
        'upcoming': upcoming,
        'past': past,
    }
    return render(request, 'appointments.html', context)


@login_required
def find_pet_shops_view(request):
    """Standalone page to find pet shops and vets using OpenStreetMap"""
    # Get all active clinics with coordinates
    clinics = Clinic.objects.filter(is_active=True).exclude(latitude__isnull=True)

    context = {
        'clinics': clinics,
        'page_title': 'Find Pet Shops & Vets Near You',
    }
    return render(request, 'find_pet_shops_osm.html', context)


@login_required
def book_appointment_view(request):
    """Book a new appointment (Plus users only) with OpenStreetMap"""

    # Check if user can book appointments
    if not request.user.subscription.can_book_appointments():
        messages.warning(request, '🔒 Upgrade to Plus to book appointments!')
        return redirect('subscription')

    # Get user's pets
    user_pets = Pet.objects.filter(owner=request.user)

    if not user_pets.exists():
        messages.error(request, 'Please add a pet before booking an appointment.')
        return redirect('profile')

    # Get all active clinics
    clinics = Clinic.objects.filter(is_active=True).exclude(latitude__isnull=True)

    if request.method == 'POST':
        pet_id = request.POST.get('pet')
        clinic_id = request.POST.get('clinic')
        appointment_date = request.POST.get('date')
        appointment_time = request.POST.get('time')
        purpose = request.POST.get('purpose')
        notes = request.POST.get('notes', '')

        # Validation
        try:
            pet = Pet.objects.get(id=pet_id, owner=request.user)
            clinic = Clinic.objects.get(id=clinic_id)
        except (Pet.DoesNotExist, Clinic.DoesNotExist):
            messages.error(request, 'Invalid selection.')
            return redirect('book_appointment')

        # Check if date is not in the past
        appointment_date_obj = datetime.strptime(appointment_date, '%Y-%m-%d').date()
        if appointment_date_obj < date.today():
            messages.error(request, 'Cannot book appointments in the past.')
            return redirect('book_appointment')

        # Create appointment
        appointment = Appointment.objects.create(
            owner=request.user,
            pet=pet,
            clinic=clinic,
            date=appointment_date_obj,
            time=appointment_time,
            purpose=purpose,
            notes=notes,
            status='scheduled'
        )

        messages.success(request, f'✅ Appointment booked at {clinic.name} on {appointment_date} at {appointment_time}!')
        return redirect('appointments')

    context = {
        'pets': user_pets,
        'clinics': clinics,
    }
    return render(request, 'book_appointment.html', context)


@login_required
def search_clinics_ajax(request):
    """AJAX endpoint to search clinics by location or type"""
    il = request.GET.get('il', '')
    ilce = request.GET.get('ilce', '')
    clinic_type = request.GET.get('type', 'all')

    clinics = Clinic.objects.filter(is_active=True).exclude(latitude__isnull=True)

    # Filter by province
    if il:
        clinics = clinics.filter(il__icontains=il)

    # Filter by district
    if ilce:
        clinics = clinics.filter(ilce__icontains=ilce)

    # Filter by type
    if clinic_type != 'all':
        clinics = clinics.filter(clinic_type=clinic_type)

    # Prepare data
    clinic_data = [
        {
            'id': clinic.id,
            'name': clinic.name,
            'type': clinic.get_clinic_type_display(),
            'address': clinic.address,
            'phone': clinic.phone,
            'location': clinic.full_location,
            'latitude': float(clinic.latitude),
            'longitude': float(clinic.longitude),
        }
        for clinic in clinics
    ]

    return JsonResponse({'clinics': clinic_data})


@login_required
def cancel_appointment_view(request, appointment_id):
    """Cancel an appointment"""
    appointment = get_object_or_404(Appointment, id=appointment_id, owner=request.user)

    if request.method == 'POST':
        if appointment.status == 'cancelled':
            messages.info(request, 'This appointment is already cancelled.')
        elif appointment.status == 'completed':
            messages.warning(request, 'Cannot cancel a completed appointment.')
        else:
            appointment.status = 'cancelled'
            appointment.save()
            messages.success(request, f'Appointment for {appointment.pet.name} has been cancelled.')

        return redirect('appointments')

    return redirect('appointments')


@login_required
def complete_appointment_view(request, appointment_id):
    """Mark appointment as completed"""
    appointment = get_object_or_404(Appointment, id=appointment_id, owner=request.user)

    if request.method == 'POST':
        if appointment.status == 'cancelled':
            messages.warning(request, 'Cannot complete a cancelled appointment.')
        elif appointment.status == 'completed':
            messages.info(request, 'This appointment is already marked as completed.')
        else:
            appointment.status = 'completed'
            appointment.save()
            messages.success(request, f'Appointment for {appointment.pet.name} marked as completed.')

        return redirect('appointments')

    return redirect('appointments')


@login_required
def appointment_detail_view(request, appointment_id):
    """View appointment details"""
    appointment = get_object_or_404(Appointment, id=appointment_id, owner=request.user)

    context = {
        'appointment': appointment,
    }
    return render(request, 'appointment_detail.html', context)
