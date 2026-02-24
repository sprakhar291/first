from django.urls import path
from csk.views import *
app_name="anything"
urlpatterns = [
    path("Captain/", Captain, name='Captain'),
    path("ViceCaptain/", ViceCaptain, name="ViceCaptain"),
    
]
