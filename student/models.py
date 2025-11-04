from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=255)
    rollno = models.IntegerField(blank=True, null=True)
    city = models.CharField(max_length=255)

    def __str__(self):
     return self.name

