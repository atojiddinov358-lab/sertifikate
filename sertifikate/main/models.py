from django.db import models




class Users(models.Model):
    name = models.CharField(max_length=100)
    surname = models.CharField(max_length=102)
    age = models.SmallIntegerField()

    def __str__(self):
        return self.name

class Phonenumber(models.Model):
    user = models.ForeignKey(Users, on_delete=models.CASCADE)
    number = models.CharField(max_length=30)

# Create your models here.
