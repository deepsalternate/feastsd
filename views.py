from .import views
from django.urls import path    
from django.contrib import admin


def home(request):
    return views.home(request)


def about(request):
    item1=additon.getall()
    context = {
        'item1': item1,
    }
    return views.about(request, context)


def contact(request):
    datac=additon.getall()
    context={
        'phone': datac[0].phone,
        'email': datac[0].email,
        'address': datac[0].address,
        'social': datac[0].social,
    }
    return views.contact(request, context)