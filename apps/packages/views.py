from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator
from django.db.models import Q
from .models import TourPackage
from apps.destinations.models import Destination

def package_list(request):
    packages = TourPackage.objects.all()
    destinations = Destination.objects.all()

    # Search and Filter Logic
    search_query = request.GET.get('search', '')
    dest_filter = request.GET.get('destination', '')
    max_price = request.GET.get('price', '')

    if search_query:
        packages = packages.filter(
            Q(package_name__icontains=search_query) | 
            Q(description__icontains=search_query)
        )
    if dest_filter:
        packages = packages.filter(destination_id=dest_filter)
    if max_price:
        packages = packages.filter(price__lte=max_price)

    paginator = Paginator(packages, 6) # 6 per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'page_obj': page_obj,
        'destinations': destinations,
        'search_query': search_query,
        'selected_dest': dest_filter,
        'selected_price': max_price
    }
    return render(request, 'packages/list.html', context)

def package_detail(request, pk):
    package = get_object_or_404(TourPackage, pk=pk)
    return render(request, 'packages/detail.html', {'package': package})