from django.contrib import admin
from .models import Trip, ItineraryItem, BudgetItem


class ItineraryItemInline(admin.TabularInline):
    model  = ItineraryItem
    extra  = 1
    fields = ('day_number', 'activity', 'destination', 'time', 'notes')


class BudgetItemInline(admin.TabularInline):
    model  = BudgetItem
    extra  = 1
    fields = ('category', 'description', 'estimated_cost')


@admin.register(Trip)
class TripAdmin(admin.ModelAdmin):
    list_display   = ('trip_name', 'start_date', 'end_date', 'travelers', 'num_days', 'total_budget', 'created_at')
    list_filter    = ('start_date',)
    search_fields  = ('trip_name',)
    filter_horizontal = ('destinations',)
    inlines        = [ItineraryItemInline, BudgetItemInline]
    readonly_fields = ('created_at',)

    def num_days(self, obj):
        return obj.num_days
    num_days.short_description = 'Days'

    def total_budget(self, obj):
        return f'PKR {obj.total_budget:,.0f}'
    total_budget.short_description = 'Budget'


@admin.register(ItineraryItem)
class ItineraryItemAdmin(admin.ModelAdmin):
    list_display  = ('trip', 'day_number', 'activity', 'destination', 'time')
    list_filter   = ('trip',)
    search_fields = ('activity', 'trip__trip_name')


@admin.register(BudgetItem)
class BudgetItemAdmin(admin.ModelAdmin):
    list_display  = ('trip', 'category', 'description', 'estimated_cost')
    list_filter   = ('category', 'trip')
    search_fields = ('description', 'trip__trip_name')
