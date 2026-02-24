from django.urls import path
from mi.views import *
app_name="everything"
urlpatterns = [
    path("Captain/", Captain, name="Captain"),
    path("ViceCaptain/", ViceCaptain, name="ViceCaptain"),
]
