from django.urls import path
from .views import owner_dashboard

urlpatterns = [
    path('', owner_dashboard, name='owner-dashboard'),
]
