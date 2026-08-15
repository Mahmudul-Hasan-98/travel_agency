from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Booking
from .forms import BookingForm
from apps.packages.models import TourPackage

@login_required
def create_booking(request, package_id):
    package = get_object_or_404(TourPackage, pk=package_id)
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.user = request.user
            booking.package = package
            booking.save()
            messages.success(request, 'Your booking has been placed successfully and is pending approval!')
            return redirect('dashboard')
    else:
        initial_data = {
            'full_name': f"{request.user.first_name} {request.user.last_name}".strip() or request.user.username,
            'email': request.user.email
        }
        form = BookingForm(initial=initial_data)

    return render(request, 'bookings/create.html', {'form': form, 'package': package})

@login_required
def cancel_booking(request, pk):
    booking = get_object_or_404(Booking, pk=pk, user=request.user)
    if booking.status == 'Pending':
        booking.status = 'Cancelled'
        booking.save()
        messages.success(request, 'Booking cancelled successfully.')
    else:
        messages.error(request, 'Approved or completed bookings cannot be cancelled.')
    return redirect('dashboard')