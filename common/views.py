from django.contrib import messages
from django.http import HttpRequest, HttpResponse
from django.shortcuts import render, redirect
from django_ratelimit.decorators import ratelimit

from common.forms import ContactForm
from common.tasks import send_contact_email


def home_view(request: HttpRequest) -> HttpResponse:
    return render(request, 'common/home.html')

def about_view(request: HttpRequest) -> HttpResponse:
    return render(request, 'common/about.html')
@ratelimit(key='ip', rate='5/m', method='POST', block=True)
def contact_view(request: HttpRequest) -> HttpResponse:
    form = ContactForm(request.POST if request.method == 'POST' else None)

    if request.method == 'POST' and form.is_valid():
        send_contact_email.delay(
            name=form.cleaned_data['name'],
            email=form.cleaned_data['email'],
            message=form.cleaned_data['message'],
        )

        messages.success(
            request,
            'Thank you! Your message has been submitted successfully.'
        )

        return redirect(request.path)

    context = {
        'form': form,
    }

    return render(request, 'common/contact.html', context)

def page_not_found(request, exception):
    return render(request, 'common/404.html', status=404)


