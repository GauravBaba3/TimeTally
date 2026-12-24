from django.http import HttpResponse
from django.urls import path


def home(request):
    return HttpResponse("TimeTally is live on Coolify!")


urlpatterns = [
    path('', home, name='home'),
]
