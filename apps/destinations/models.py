from django.db import models

class Destination(models.Model):
    name = models.CharField(max_length=150)
    country = models.CharField(max_length=100)
    description = models.TextField()
    image = models.ImageField(upload_to='destinations/')
    best_season = models.CharField(max_length=100, help_text="e.g. October to March")
    estimated_cost = models.DecimalField(max_digits=10, decimal_places=2)
    created_date = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_date']

    def __str__(self):
        return f"{self.name}, {self.country}"