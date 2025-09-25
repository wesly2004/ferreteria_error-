from django.urls import path
from . import views
from django.shortcuts import render

app_name = 'store'

urlpatterns = [
    path('', views.home, name='home'),
    path('productos/', views.productos, name='productos'),
    path('productos/<slug:slug>/', views.producto_detail, name='producto_detail'),
    path('contacto/', views.contacto, name='contacto'),
    path('acerca/', views.acerca, name='acerca'),
   path('test-static/', lambda r: render(r, 'store/test_static.html')),
]


# Note: The urlpatterns list routes URLs to views. For more information please see: