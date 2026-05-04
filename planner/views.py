from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Trip, ItineraryItem, BudgetItem
from .forms import TripForm, ItineraryItemForm, BudgetItemForm


def trip_create(request):
    form = TripForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        trip = form.save()
        messages.success(request, f'Trip "{trip.trip_name}" created successfully!')
        return redirect('trip-detail', pk=trip.pk)
    return render(request, 'planner/trip_form.html', {'form': form})


def trip_list(request):
    trips = Trip.objects.prefetch_related('destinations', 'budget_items').all()
    total_days = sum(t.num_days for t in trips)
    return render(request, 'planner/trip_list.html', {'trips': trips, 'total_days': total_days})


def trip_detail(request, pk):
    trip = get_object_or_404(
        Trip.objects.prefetch_related('destinations', 'itinerary_items__destination', 'budget_items'),
        pk=pk
    )
    items_by_day = {}
    for item in trip.itinerary_items.all():
        items_by_day.setdefault(item.day_number, []).append(item)

    itinerary_form = ItineraryItemForm()
    budget_form    = BudgetItemForm()
    itinerary_form.fields['destination'].queryset = trip.destinations.all()

    context = {
        'trip':           trip,
        'items_by_day':   dict(sorted(items_by_day.items())),
        'total_budget':   trip.total_budget,
        'itinerary_form': itinerary_form,
        'budget_form':    budget_form,
    }
    return render(request, 'planner/trip_detail.html', context)


def trip_delete(request, pk):
    trip = get_object_or_404(Trip, pk=pk)
    if request.method == 'POST':
        name = trip.trip_name
        trip.delete()
        messages.success(request, f'Trip "{name}" deleted.')
        return redirect('trip-list')
    return render(request, 'planner/trip_confirm_delete.html', {'trip': trip})


def add_itinerary_item(request, pk):
    trip = get_object_or_404(Trip, pk=pk)
    if request.method == 'POST':
        form = ItineraryItemForm(request.POST)
        if form.is_valid():
            item      = form.save(commit=False)
            item.trip = trip
            item.save()
            messages.success(request, 'Activity added.')
        else:
            messages.error(request, 'Please fix the errors.')
    return redirect('trip-detail', pk=pk)


def delete_itinerary_item(request, pk):
    item    = get_object_or_404(ItineraryItem, pk=pk)
    trip_pk = item.trip.pk
    if request.method == 'POST':
        item.delete()
        messages.success(request, 'Activity removed.')
    return redirect('trip-detail', pk=trip_pk)


def add_budget_item(request, pk):
    trip = get_object_or_404(Trip, pk=pk)
    if request.method == 'POST':
        form = BudgetItemForm(request.POST)
        if form.is_valid():
            bi      = form.save(commit=False)
            bi.trip = trip
            bi.save()
            messages.success(request, 'Budget item added.')
        else:
            messages.error(request, 'Please fix the errors.')
    return redirect('trip-detail', pk=pk)


def delete_budget_item(request, pk):
    item    = get_object_or_404(BudgetItem, pk=pk)
    trip_pk = item.trip.pk
    if request.method == 'POST':
        item.delete()
        messages.success(request, 'Budget item removed.')
    return redirect('trip-detail', pk=trip_pk)
