from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def Captain(request):
    return HttpResponse("<h1>Kohli is the Captain of RCB</h1>")

def ViceCaptain(request):
    return HttpResponse("<h2>AB De Villiers is the Vice-Captain of RCB</h2>")