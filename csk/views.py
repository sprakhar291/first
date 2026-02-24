from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def Captain(request):
    return HttpResponse("<h1>MS Dhoni is the Captain of CSK</h1>")

def ViceCaptain(request):
    return HttpResponse("<h2>Suresh Raina is the VC of CSK</h2>")