from django.shortcuts import render
from .models import GalleryImage

def gallery_view(request):
    images = GalleryImage.objects.all().order_by('-upload_date')
    return render(request, 'gallery/gallery.html', {'images': images})