from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def home(request):
    return HttpResponse("this is a home page")
def contact(request):
    return HttpResponse("this is a contact us  page")
def menu (request):
    return HttpResponse("this is a menu page")
def gallery(request):
    return HttpResponse("this is a gallery page")
def about(request):
    return HttpResponse("this is a aboutus page")
def cart(request):
    return HttpResponse("This is cart page.")
