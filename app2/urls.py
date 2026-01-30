from django.contrib import admin
from django.urls import path
from . import views
urlpatterns = [
    path('', views.f1),
    path('names/<str:name>',views.f2),
    path('visitors/', views.track_visitors),
   
    
]
