from django.http import HttpResponse
from django.urls import path
from coreapp import views


urlpatterns = [
    path('', views.home, name='home'),
]
