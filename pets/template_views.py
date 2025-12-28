# pets/template_views.py
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.models import User
from django.contrib import messages
from .models import Pet


def register_view(request):
    """User registration"""
    if request.user.is_authenticated:
        return redirect('profile')

    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        first_name = request.POST.get('first_name', '')
        last_name = request.POST.get('last_name', '')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')

        # Validation
        if password1 != password2:
            messages.error(request, 'Passwords do not match!')
            return render(request, 'register_HASTI.html')

        if len(password1) < 6:
            messages.error(request, 'Password must be at least 6 characters long!')
            return render(request, 'register_HASTI.html')

        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists!')
            return render(request, 'register_HASTI.html')

        if User.objects.filter(email=email).exists():
            messages.error(request, 'Email already registered!')
            return render(request, 'register_HASTI.html')

        # Create user
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password1,
            first_name=first_name,
            last_name=last_name
        )

        messages.success(request, 'Account created successfully! Please login.')
        return redirect('login')

    return render(request, 'register_HASTI.html')


def login_view(request):
    """User login"""
    if request.user.is_authenticated:
        return redirect('profile')

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome back, {user.first_name or user.username}!')
            return redirect('profile')
        else:
            messages.error(request, 'Invalid username or password!')

    return render(request, 'login_HASTI.html')


@login_required
def logout_view(request):
    """User logout"""
    logout(request)
    messages.info(request, 'You have been logged out.')
    return redirect('login')


@login_required
def profile_view(request):
    """User profile showing all their pets"""
    pets = Pet.objects.filter(owner=request.user).order_by('-created_at')
    context = {
        'pets': pets
    }
    return render(request, 'profile.html', context)


@login_required
def add_pet_view(request):
    """Add a new pet"""
    if request.method == 'POST':
        name = request.POST.get('name')
        species = request.POST.get('species')
        gender = request.POST.get('gender', '')
        date_of_birth = request.POST.get('date_of_birth') or None
        notes = request.POST.get('notes', '')

        # Handle breed - use custom breed if provided, otherwise use selected breed
        custom_breed = request.POST.get('custom_breed', '').strip()
        selected_breed = request.POST.get('breed', '')

        # Priority: custom_breed > selected_breed
        if custom_breed:
            breed = custom_breed
        else:
            breed = selected_breed

        # Handle photo upload
        photo = request.FILES.get('photo')  # Get uploaded file

        # Create pet
        pet = Pet.objects.create(
            owner=request.user,
            name=name,
            species=species,
            breed=breed,
            gender=gender,
            date_of_birth=date_of_birth,
            notes=notes,
            photo=photo  # Save photo
        )

        messages.success(request, f'{pet.name} has been added successfully!')
        return redirect('profile')

    return redirect('profile')


@login_required
def edit_pet_view(request, pet_id):
    """Edit a pet"""
    pet = get_object_or_404(Pet, id=pet_id, owner=request.user)

    if request.method == 'POST':
        pet.name = request.POST.get('name')
        pet.species = request.POST.get('species')
        pet.gender = request.POST.get('gender', '')
        pet.date_of_birth = request.POST.get('date_of_birth') or None
        pet.notes = request.POST.get('notes', '')

        # Handle breed - use custom breed if provided, otherwise use selected breed
        custom_breed = request.POST.get('custom_breed', '').strip()
        selected_breed = request.POST.get('breed', '')

        # Priority: custom_breed > selected_breed
        if custom_breed:
            pet.breed = custom_breed
        else:
            pet.breed = selected_breed

        # Handle photo upload (only update if new photo is uploaded)
        if 'photo' in request.FILES:
            pet.photo = request.FILES['photo']

        # Handle photo removal
        if request.POST.get('remove_photo') == 'true':
            pet.photo = None

        pet.save()

        messages.success(request, f'{pet.name} has been updated successfully!')
        return redirect('profile')

    context = {'pet': pet}
    return render(request, 'edit_pet_HASTI.html', context)


@login_required
def delete_pet_view(request, pet_id):
    """Delete a pet"""
    pet = get_object_or_404(Pet, id=pet_id, owner=request.user)

    if request.method == 'POST':
        pet_name = pet.name

        # Delete photo file if exists
        if pet.photo:
            pet.photo.delete()

        pet.delete()
        messages.success(request, f'{pet_name} has been removed from your pets.')

    return redirect('profile')