from django.db import models
from django.contrib.auth.models import User

class veg_model(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    ingredients = models.TextField()
    description = models.TextField()
    images = models.ImageField(upload_to='veg_images/')

# Create your models here.
