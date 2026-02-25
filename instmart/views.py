from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def milk(request):
    return HttpResponse('<h1>Badammilk,buttermilk is very Good in Helth</h1>')

def sweet(request):
    return HttpResponse('<h1><marquee>Gilebi Badisha Cowa this sweets very famouse in Ballary</marquee></h1>')
