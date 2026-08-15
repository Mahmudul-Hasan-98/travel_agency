from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import RegistrationForm, UserUpdateForm
from apps.destinations.models import Destination
from apps.packages.models import TourPackage
from apps.gallery.models import Testimonial
from apps.bookings.models import Booking

def home_view(request):
    featured_destinations = Destination.objects.all()[:3]
    featured_packages = TourPackage.objects.filter(is_featured=True)[:3]
    testimonials = Testimonial.objects.all()[:3]
    return render(request, 'home.html', {
        'destinations': featured_destinations,
        'packages': featured_packages,
        'testimonials': testimonials
    })

def about_view(request):
    return render(request, 'about.html')

def register_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            messages.success(request, 'Account created successfully! You can now log in.')
            return redirect('login')
    else:
        form = RegistrationForm()
    return render(request, 'accounts/register.html', {'form': form})

def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f'Welcome back, {user.username}!')
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid username or password.')
    else:
        form = AuthenticationForm()
    return render(request, 'accounts/login.html', {'form': form})

@login_required
def logout_view(request):
    logout(request)
    messages.info(request, 'Logged out successfully.')
    return redirect('home')

@login_required
def dashboard_view(request):
    if request.method == 'POST':
        form = UserUpdateForm(request.POST, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('dashboard')
    else:
        form = UserUpdateForm(instance=request.user)

    user_bookings = Booking.objects.filter(user=request.user).order_by('-booking_date')
    context = {
        'form': form,
        'bookings': user_bookings,
        'total_bookings': user_bookings.count(),
        'upcoming_tours': user_bookings.filter(status='Approved').count()
    }
    return render(request, 'accounts/dashboard.html', context)

def custom_404(request, exception):
    return render(request, '404.html', status=404)