from django.shortcuts import render
from django.http import HttpResponse, HttpResponseRedirect
from django.template import loader
from .models import ContactMessages
from django.urls import reverse
# Create your views here.


def index(request):
    template = loader.get_template('portfolio/index.html')
    return HttpResponse(template.render())


def works(request):
    template = loader.get_template('portfolio/works.html')
    return HttpResponse(template.render())


def work(request):
    template = loader.get_template('portfolio/work.html')
    return HttpResponse(template.render())


def contact(request):
    if request.method == "POST":
        email = request.POST.get('email')
        message = request.POST.get('message')
        subject = request.POST.get('subject')

        ContactMessages.objects.create(
            email=email,
            subject=subject,
            message=message
        )

        return HttpResponseRedirect(reverse('portfolio:thankspage'))

    template = loader.get_template('portfolio/contact.html')
    return HttpResponse(template.render({}, request))


def about(request):
    template = loader.get_template('portfolio/about.html')
    return HttpResponse(template.render())


def close(request):
    template = loader.get_template('portfolio/thankyou.html')
    return HttpResponse(template.render())
