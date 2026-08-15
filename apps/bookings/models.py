from django.db import models
from django.contrib.auth.models import User
from apps.packages.models import TourPackage  # <-- Full path here

class Booking(models.Model):
    STATUS_CHOICES = (
        ('Pending', 'Pending'),
        ('Approved', 'Approved'),
        ('Cancelled', 'Cancelled'),
        ('Completed', 'Completed'),
    )

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='bookings')
    package = models.ForeignKey(TourPackage, on_delete=models.CASCADE, related_name='bookings')
    full_name = models.CharField(max_length=150)
    email = models.EmailField()
    phone_number = models.CharField(max_length=20)
    number_of_travelers = models.PositiveIntegerField(default=1)
    travel_date = models.DateField()
    special_request = models.TextField(blank=True, null=True)
    total_price = models.DecimalField(max_digits=10, decimal_places=2, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    booking_date = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.total_price and self.package:
            self.total_price = self.package.price * self.number_of_travelers
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Booking #{self.id} - {self.full_name} ({self.package.package_name})"