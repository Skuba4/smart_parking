from django.contrib.postgres.fields import ArrayField
from django.db import models

class Auto(models.Model):
    photo = models.ImageField(upload_to="photos/")
    numbers = ArrayField(models.CharField(max_length=20), default=list, blank=True)

    class Meta:
        verbose_name = 'Машина'
        verbose_name_plural = 'Машины'

