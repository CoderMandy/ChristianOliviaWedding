from django.urls import path
from . import views

urlpatterns = [
    # Static Pages
    path('', views.home, name="home"),
    path('ourstory/', views.ourstory, name="ourstory"),
    path('details/', views.details, name="details"),
    path('contact/', views.contact, name="contact"),

    # Guest & RSVP CRUD URLs
    path('guests/', views.guest_list, name='guest_list'),
    path('guests/new/', views.guest_create, name='guest_create'),
    path('guests/<pk>/edit/', views.guest_update, name="guest_update"),
    path('guests/<pk>/delete/', views.guest_delete, name="guest_delete"),
]