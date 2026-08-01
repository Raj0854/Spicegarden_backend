from django.shortcuts import render
from django.http import HttpResponse
from django.views import View
# Create your views here.
class MYview(View):
    def get(self,request):
        return HttpResponse("this is class based view.")
    