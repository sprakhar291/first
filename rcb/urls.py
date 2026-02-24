from django.urls import path
from rcb.views import *
app_name="something"
urlpatterns = [
    path("Captain/", Captain, name="Captain"),
    path("ViceCaptain/", ViceCaptain, name="ViceCaptain"),
    
]
