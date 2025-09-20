from django.core.exceptions import ValidationError
from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse
import re
from django.utils import timezone


def validation_image_size(img):
    max_size = 2

    if img.size > max_size *1024 *1024:
        raise ValidationError(f"File size {img.size} exceeds the {max_size} MB limit!")

def validation_range(value):
    if not re.fullmatch(r'\d+-\d+', value):
        raise ValidationError("Numbers must be in a 1-5 format!")

    min_val, max_val = map(int, value.split('-'))

    if min_val > max_val:
        raise ValidationError(f"{max_val} is not greater than {min_val}!")

    if max_val < 0 or min_val < 0:
        raise ValidationError("Numbers must not be negative!")

class Report(models.Model):
    name = models.CharField(blank=False, null=False, max_length=30)
    longitude = models.DecimalField(max_digits=9, decimal_places=6,blank=False, null=False)
    latitude = models.DecimalField(max_digits=9, decimal_places=6,blank=False, null=False)
    media = models.ImageField(upload_to='animals/', validators=[validation_image_size], blank=True)
    description = models.TextField(max_length=500)
    huntable = models.BooleanField(default=False)
    invasive = models.BooleanField(default=False)
    created_time = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

