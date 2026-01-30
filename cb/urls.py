from django.contrib import admin
from django.urls import path
from . import views
urlpatterns = [
    path('', views.contact_index),
    path('index', views.contact_index,name='index'),
    path('index/<int:msg_type>', views.contact_index,name='index'),
    path('contact_create/', views.contact_create,name='contact_create'),
    path('contact_insert/', views.contact_insert),
    path('contact_delete/<int:id>/', views.contact_delete,name='contact_delete'),
    path('contact_edit/<int:id>/', views.contact_edit,name='contact_edit'),
    path('contact_update/', views.contact_update),
    
]
