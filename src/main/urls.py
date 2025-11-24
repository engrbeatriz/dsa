from django.urls import path
from . import views


urlpatterns = [
    path('', views.home, name='home'),
    path('landing/', views.landing, name='landing'),
    path("organizations/", views.organizations, name="organizations"),
    path('events/', views.list_events, name='event_list'),
    path('events/create/', views.create_event, name='create_event'),
]

