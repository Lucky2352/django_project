from django.db import models

class PG(models.Model):
    name = models.CharField(max_length=100)
    address = models.TextField()
    total_floors = models.PositiveIntegerField()

    def __str__(self):
        return self.name

class Room(models.Model):
    pg = models.ForeignKey(PG, on_delete=models.CASCADE, related_name='rooms')
    room_number = models.CharField(max_length=10)
    floor = models.PositiveIntegerField()
    total_beds = models.PositiveIntegerField()
    rent_per_bed = models.PositiveIntegerField()

    def __str__(self):
        return f"Room {self.room_number}"

class Bed(models.Model):
    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name='beds')
    bed_number = models.CharField(max_length=5)
    is_occupied = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.room.room_number} - Bed {self.bed_number}"
