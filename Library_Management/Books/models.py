from django.db import models

# Create your models here.

class Books(models.Model):
    name = models.CharField(max_length=30)
    author = models.CharField(max_length=40)
    date = models.DateField()
    desc = models.CharField(max_length=100)
    price = models.IntegerField()
    