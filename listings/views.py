from django.core.paginator import Paginator
from django.shortcuts import get_object_or_404, render

from .models import Listing
from django.shortcuts import redirect


def home(request):
    listings = Listing.objects.order_by('-created_at')
    featured = listings[:4]
    paginator = Paginator(listings, 10)
    page = request.GET.get('page')
    page_obj = paginator.get_page(page)
    return render(request, 'listings/home.html', {'page_obj': page_obj, 'featured': featured})


def listing_detail(request, pk):
    obj = get_object_or_404(Listing, pk=pk)
    return render(request, 'listings/listing_detail.html', {'listing': obj})


def search(request):
    qs = Listing.objects.all().order_by('-created_at')
    city = request.GET.get('city')
    min_price = request.GET.get('min_price')
    max_price = request.GET.get('max_price')

    if city:
        qs = qs.filter(city__icontains=city)
    if min_price:
        try:
            qs = qs.filter(price__gte=float(min_price))
        except ValueError:
            pass
    if max_price:
        try:
            qs = qs.filter(price__lte=float(max_price))
        except ValueError:
            pass

    paginator = Paginator(qs, 10)
    page_obj = paginator.get_page(request.GET.get('page'))
    context = {'page_obj': page_obj, 'query': request.GET}
    return render(request, 'listings/search.html', context)


def by_type(request, listing_type):
    qs = Listing.objects.filter(listing_type=listing_type).order_by('-created_at')
    paginator = Paginator(qs, 10)
    page_obj = paginator.get_page(request.GET.get('page'))
    title = 'Buy' if listing_type == Listing.SALE else 'Rent'
    return render(request, 'listings/by_type.html', {'page_obj': page_obj, 'title': title})


def by_category(request, category):
    qs = Listing.objects.filter(category=category).order_by('-created_at')
    paginator = Paginator(qs, 12)
    page_obj = paginator.get_page(request.GET.get('page'))
    return render(request, 'listings/by_category.html', {'page_obj': page_obj, 'category': category})
