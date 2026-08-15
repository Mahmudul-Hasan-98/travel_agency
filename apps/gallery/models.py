from django.db import models

class GalleryImage(models.Model):
    image = models.ImageField(upload_to='gallery/')
    caption = models.CharField(max_length=200)
    upload_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.caption

class Testimonial(models.Model):
    customer_name = models.CharField(max_length=100)
    photo = models.ImageField(upload_to='testimonials/')
    rating = models.PositiveIntegerField(default=5)
    review = models.TextField()
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.customer_name} ({self.rating} Stars)"