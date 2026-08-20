

from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader
from .models import Profile

# Create your views here.


def home(request):
    template = loader.get_template('main.html')
    return HttpResponse(template.render())


def contact(request):
    template = loader.get_template('contact.html')
    return HttpResponse(template.render())


def service(request):
    all_users = Profile.objects.all().values()
    template = loader.get_template('services.html')
    context = {
        'mymembers': all_users
    }
    return HttpResponse(template.render(context, request))


def detail(request, id):
    user = Profile.objects.get(id=id)
    template = loader.get_template('details.html')
    context = {
        'mymember': user
    }
    return HttpResponse(template.render(context, request))
