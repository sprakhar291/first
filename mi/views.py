from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def Captain(request):
    return HttpResponse("<h1>Roht Sharma is the Captain of MI</h1>")

def ViceCaptain(request):
    return HttpResponse("<h2>SKY is the Vice-Captain of MI</h2>")