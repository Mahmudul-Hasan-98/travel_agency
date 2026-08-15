from django.urls import path
from . import views

urlpatterns = [
    path('create/<int:package_id>/', views.create_booking, name='create_booking'),
    path('cancel/<int:pk>/', views.cancel_booking, name='cancel_booking'),
]