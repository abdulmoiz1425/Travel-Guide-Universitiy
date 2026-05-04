from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from .models import Destination, Region, DestinationType


def home(request):
    featured = Destination.objects.filter(is_featured=True).select_related(
        'region', 'destination_type'
    )[:6]
    if featured.count() < 6:
        featured = Destination.objects.select_related('region', 'destination_type')[:6]
    return render(request, 'home/home.html', {'featured_destinations': featured})


def destination_list(request):
    destinations = Destination.objects.select_related('region', 'destination_type').all()
    regions      = Region.objects.all()
    types        = DestinationType.objects.all()

    query     = request.GET.get('q', '').strip()
    region_id = request.GET.get('region', '')
    type_id   = request.GET.get('type', '')

    if query:
        destinations = destinations.filter(
            Q(name__icontains=query) |
            Q(region__name__icontains=query) |
            Q(short_description__icontains=query)
        )
    if region_id:
        destinations = destinations.filter(region_id=region_id)
    if type_id:
        destinations = destinations.filter(destination_type_id=type_id)

    context = {
        'destinations': destinations,
        'regions':      regions,
        'types':        types,
        'query':        query,
        'region_id':    region_id,
        'type_id':      type_id,
        'count':        destinations.count(),
    }
    return render(request, 'destinations/destination_list.html', context)


def destination_detail(request, pk):
    destination = get_object_or_404(
        Destination.objects.select_related('region', 'destination_type'), pk=pk
    )
    nearby = Destination.objects.filter(
        region=destination.region
    ).exclude(pk=pk).select_related('region', 'destination_type')[:3]

    context = {
        'destination': destination,
        'nearby':      nearby,
    }
    return render(request, 'destinations/destination_detail.html', context)
