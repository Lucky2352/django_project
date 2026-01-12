from django.urls import path
from . import views

urlpatterns = [
    path('generate/', views.generate_rent, name='generate_rent'),
    path('', views.rent_list, name='rent_list'),
]
