from django.db import models
from apps.destinations.models import Destination

class TourPackage(models.Model):
    destination = models.ForeignKey(Destination, on_delete=models.CASCADE, related_name='packages')
    package_name = models.CharField(max_length=200)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    duration = models.CharField(max_length=50, help_text="e.g. 5 Days / 4 Nights")
    hotel = models.CharField(max_length=150)
    transportation = models.CharField(max_length=150)
    max_travelers = models.PositiveIntegerField()
    package_image = models.ImageField(upload_to='packages/')
    is_featured = models.BooleanField(default=False)
    created_date = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_date']

    def __str__(self):
        return f"{self.package_name} ({self.destination.name})"