from django import forms
from .models import ContactMessage


class ContactForm(forms.ModelForm):
    class Meta:
        model  = ContactMessage
        fields = ['name', 'email', 'subject', 'message']
        widgets = {
            'name':    forms.TextInput(attrs={'class': 'form-control-custom', 'placeholder': 'e.g. Ahmed Khan'}),
            'email':   forms.EmailInput(attrs={'class': 'form-control-custom', 'placeholder': 'e.g. ahmed@example.com'}),
            'subject': forms.TextInput(attrs={'class': 'form-control-custom', 'placeholder': 'e.g. Question about Hunza Valley'}),
            'message': forms.Textarea(attrs={'class': 'form-control-custom', 'rows': 6, 'placeholder': 'Write your message here...'}),
        }
        error_messages = {
            'name':    {'required': 'Full name is required.'},
            'email':   {'required': 'Email address is required.', 'invalid': 'Please enter a valid email.'},
            'subject': {'required': 'Subject is required.'},
            'message': {'required': 'Message cannot be empty.'},
        }
