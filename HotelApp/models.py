from django.db import models

class Room (models.Model):
    number = models.CharField(max_length=64)
    type = models.CharField(max_length=64)
    price = models.IntegerField() 

    def __str__(self):
        return f"{ self.number} {self.type} {self.price}"
    
class Reservation (models.Model):
    name = models.CharField(max_length=64) 
    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name="reservations")
    checkin = models.DateField (null= True, blank= True)
    checkout =models.DateField(null= True, blank= True)

    def __str__(self):
        return f"{self.name} {self.room.number} {self.checkin} {self.checkout}"


