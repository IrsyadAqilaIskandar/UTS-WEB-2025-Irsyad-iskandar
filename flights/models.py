from django.db import models

class Booking(models.Model):
    offer_id = models.CharField(max_length=200)
    carrier = models.CharField(max_length=50, blank=True)
    price = models.CharField(max_length=50, blank=True)
    passenger_name = models.CharField(max_length=200)
    passport_number = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.passenger_name} - {self.offer_id}"
