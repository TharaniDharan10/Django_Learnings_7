from django.contrib import admin
from django.urls import path
from . import views
urlpatterns = [
    path('', views.home),
    path('image_upload/', views.hotel_image_view, name='image_upload'),
    path('success/', views.success, name='success')
]
