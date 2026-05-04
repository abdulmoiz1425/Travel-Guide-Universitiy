from django.shortcuts import render, redirect
from .forms import ContactForm


def contact(request):
    form    = ContactForm(request.POST or None)
    success = False
    if request.method == 'POST' and form.is_valid():
        form.save()
        success = True
        form    = ContactForm()   # reset form after save
    return render(request, 'contact/contact.html', {'form': form, 'success': success})
