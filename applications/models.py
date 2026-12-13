from django.db import models
from accounts.models import Student


# Create your models here.
class GatepassApplication(models.Model):

    

    student = models.ForeignKey(Student, on_delete=models.CASCADE)

    reason = models.TextField()

    destination = models.CharField(max_length=200)

    departure_date = models.DateField()

    departure_time = models.TimeField()

    return_date = models.DateField()

    return_time = models.TimeField()

    status = models.CharField(
        max_length=20,
        default='Pending'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student.name} - {self.status}"

    reason = models.TextField()

    destination = models.CharField(max_length=200)

    departure_date = models.DateField()

    departure_time = models.TimeField()

    return_date = models.DateField()

    return_time = models.TimeField()

    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Approved', 'Approved'),
        ('Rejected', 'Rejected'),
    ]

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Pending'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student.name} - {self.status}"
