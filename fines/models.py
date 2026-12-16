from django.db import models

# Create your models here.

from django.db import models


class TrafficFine(models.Model):

    VIOLATION_CHOICES = [
        ('No Helmet', 'No Helmet'),
        ('Signal Jumping', 'Signal Jumping'),
        ('Over Speeding', 'Over Speeding'),
        ('No Seat Belt', 'No Seat Belt'),
        ('Wrong Parking', 'Wrong Parking'),
    ]

    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Paid', 'Paid'),
    ]

    owner_name = models.CharField(max_length=100)

    vehicle_number = models.CharField(max_length=20)

    violation = models.CharField(
        max_length=50,
        choices=VIOLATION_CHOICES
    )

    fine_amount = models.PositiveIntegerField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Pending'
    )

    def __str__(self):
        return self.vehicle_number
