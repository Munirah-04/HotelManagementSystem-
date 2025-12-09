from django.shortcuts import render , reverse
from .models import *
from django import forms
from django.http import HttpResponseRedirect
# Create your views here.

class RoomForm (forms.ModelForm):
    class Meta:
        model = Room
        fields = "__all__"
    
class ReservationForm (forms.ModelForm):
    class Meta:
        model = Reservation
        fields = "__all__"


def room_view (request):
    rooms = Room.objects.all()
    if request.method == "POST":
        form = RoomForm(request.POST)
        if form.is_valid():
           form.save()
           return HttpResponseRedirect(reverse('rooms'))
    else :
        form = RoomForm()
    return render (request, "HotelApp/room.html",{
        "rooms":rooms,
        "form": form
    })


def reservations_view (request):
    reservations = Reservation.objects.all()
    if request.method == "POST":
        form = ReservationForm(request.POST)
        if form.is_valid():
           form.save()
           return HttpResponseRedirect(reverse('reservations'))
    else :
        form = ReservationForm()
    return render (request, "HotelApp/reservation.html",{
        "reservations":reservations,
        "form": form
    })


def details_view (request, id):
    droom = Room.objects.get(id = id)
    res = droom.reservations.all()
    return render (request, "HotelApp/details.html",{
        "droom":droom,
        "res": res
    })




        