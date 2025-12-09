from django.urls import path
from . import views

urlpatterns = [
    path("rooms", views.room_view , name ="rooms"),
    path("reservations", views.reservations_view ,name = "reservations"),
    path("details/<int:id>/", views.details_view, name = "details")
    
]
