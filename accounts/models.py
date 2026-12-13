from django.db import models
from django.conf import settings

# Create your models here.

class Student(models.Model):

    user = models.OneToOneField(
    settings.AUTH_USER_MODEL,
    on_delete=models.CASCADE,
    null=True,
    blank=True,
    related_name='student_profile'
    )
        
    name=models.CharField(max_length=100)
    roll_number=models.CharField(max_length=20,unique=True)
    department=models.CharField(max_length=50)
    semester=models.IntegerField()
    phone_number=models.CharField(max_length=15)
    email=models.EmailField(unique=True)

    def __str__(self):
        return self.name
