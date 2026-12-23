from django.shortcuts import redirect
from django.contrib import messages
from django.views.decorators.http import require_POST
from .forms import ContactForm


@require_POST
def send_message(request):
    form = ContactForm(request.POST)
    if form.is_valid():
        form.save()
        messages.success(request, "Thank you! Your message has been sent successfully.")
    else:
        messages.error(request, "Please check the form and try again.")
    return redirect("/#contact")