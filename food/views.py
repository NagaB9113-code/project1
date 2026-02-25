from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
def biriyani(request):
    return HttpResponse('<h1>megana,hydrabad, is a very tasity</h1>')

def muttonbiriyani(request):
    return HttpResponse('<h1>mutton biriyani is very famose in ballari</h1>')