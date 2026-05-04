from django.db import models
from destinations.models import Destination


class Trip(models.Model):
    trip_name    = models.CharField(max_length=200)
    destinations = models.ManyToManyField(Destination, related_name='trips')
    start_date   = models.DateField()
    end_date     = models.DateField()
    travelers    = models.PositiveIntegerField(default=1)
    created_at   = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.trip_name

    @property
    def num_days(self):
        return (self.end_date - self.start_date).days

    @property
    def total_budget(self):
        return sum(item.estimated_cost for item in self.budget_items.all())

    @property
    def per_person_budget(self):
        if self.travelers and self.travelers > 0:
            return round(self.total_budget / self.travelers, 0)
        return self.total_budget

    class Meta:
        ordering = ['-created_at']


class ItineraryItem(models.Model):
    trip        = models.ForeignKey(Trip, on_delete=models.CASCADE, related_name='itinerary_items')
    day_number  = models.PositiveIntegerField()
    activity    = models.CharField(max_length=300)
    destination = models.ForeignKey(Destination, on_delete=models.SET_NULL, null=True, blank=True)
    time        = models.TimeField(null=True, blank=True)
    notes       = models.TextField(blank=True)

    def __str__(self):
        return f'Day {self.day_number}: {self.activity}'

    class Meta:
        ordering = ['day_number', 'time']


class BudgetItem(models.Model):
    CATEGORY_CHOICES = [
        ('Transport',  'Transport'),
        ('Hotel',      'Hotel'),
        ('Food',       'Food'),
        ('Activities', 'Activities'),
        ('Shopping',   'Shopping'),
        ('Other',      'Other'),
    ]

    trip           = models.ForeignKey(Trip, on_delete=models.CASCADE, related_name='budget_items')
    category       = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    description    = models.CharField(max_length=200)
    estimated_cost = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f'{self.category}: {self.description} — PKR {self.estimated_cost}'

    class Meta:
        ordering = ['category']
