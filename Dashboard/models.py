from django.db import models

# Create your models here.
class Student(models.Model):
    name = models.CharField(max_length=20)
    course = models.CharField(max_length=30)
    age = models.IntegerField()
    gender = models.CharField(max_length=15, default="male")
    email = models.EmailField(unique=True)

    def __str__(self):
        return self.name