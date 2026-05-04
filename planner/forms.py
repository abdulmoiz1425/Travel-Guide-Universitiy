from django import forms
from .models import Trip, ItineraryItem, BudgetItem
from destinations.models import Destination


class TripForm(forms.ModelForm):
    destinations = forms.ModelMultipleChoiceField(
        queryset=Destination.objects.select_related('region').all(),
        widget=forms.SelectMultiple(attrs={
            'class': 'multi-select-custom',
            'size': '7',
        }),
        error_messages={'required': 'Please select at least one destination.'}
    )

    class Meta:
        model  = Trip
        fields = ['trip_name', 'destinations', 'start_date', 'end_date', 'travelers']
        widgets = {
            'trip_name':  forms.TextInput(attrs={'class': 'form-control-custom', 'placeholder': 'e.g. Northern Pakistan Adventure 2026'}),
            'start_date': forms.DateInput(attrs={'class': 'form-control-custom', 'type': 'date'}),
            'end_date':   forms.DateInput(attrs={'class': 'form-control-custom', 'type': 'date'}),
            'travelers':  forms.NumberInput(attrs={'class': 'form-control-custom', 'min': '1', 'max': '50'}),
        }
        error_messages = {
            'trip_name': {'required': 'Trip name is required.'},
        }

    def clean(self):
        cleaned = super().clean()
        start   = cleaned.get('start_date')
        end     = cleaned.get('end_date')
        if start and end and end <= start:
            raise forms.ValidationError('End date must be after start date.')
        travelers = cleaned.get('travelers')
        if travelers is not None and travelers < 1:
            raise forms.ValidationError('At least 1 traveler is required.')
        return cleaned


class ItineraryItemForm(forms.ModelForm):
    class Meta:
        model  = ItineraryItem
        fields = ['day_number', 'activity', 'destination', 'time', 'notes']
        widgets = {
            'day_number':  forms.NumberInput(attrs={'class': 'form-control-custom', 'min': '1'}),
            'activity':    forms.TextInput(attrs={'class': 'form-control-custom', 'placeholder': 'e.g. Visit Baltit Fort'}),
            'destination': forms.Select(attrs={'class': 'form-select-custom'}),
            'time':        forms.TimeInput(attrs={'class': 'form-control-custom', 'type': 'time'}),
            'notes':       forms.TextInput(attrs={'class': 'form-control-custom', 'placeholder': 'Optional notes...'}),
        }


class BudgetItemForm(forms.ModelForm):
    class Meta:
        model  = BudgetItem
        fields = ['category', 'description', 'estimated_cost']
        widgets = {
            'category':       forms.Select(attrs={'class': 'form-select-custom'}),
            'description':    forms.TextInput(attrs={'class': 'form-control-custom', 'placeholder': 'e.g. Flight tickets'}),
            'estimated_cost': forms.NumberInput(attrs={'class': 'form-control-custom', 'min': '0', 'step': '1', 'placeholder': 'Amount in PKR'}),
        }
