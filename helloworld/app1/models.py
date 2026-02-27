from django.db import models
class MyModel(models.Model):
    name=models.CharField(max_length=100)
    year=models.IntegerField(default=0)
    grade=models.CharField(default='A')                                                                                                                                                                                                           

# Create your models here.
