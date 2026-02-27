from django.db import models
class department(models.Model):
    name = models.CharField(max_length=100)
    year =models.IntegerField(default=0)