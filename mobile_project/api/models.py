# mobile_project/api/models.py
from django.db import models
from django.contrib.auth.models import AbstractUser

# Custom user model with phone number
class User(AbstractUser):
    phone_number = models.CharField(max_length=15, unique=True)

class Place(models.Model):
    name = models.CharField(max_length=255)
    address = models.CharField(max_length=500)

    class Meta:
        unique_together = ('name', 'address')
        indexes = [models.Index(fields=['name'])]

    def average_rating(self):
        return self.reviews.aggregate(avg=models.Avg('rating'))['avg'] or 0

class Review(models.Model):
    rating = models.IntegerField()
    text = models.TextField(blank=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    place = models.ForeignKey(Place, related_name='reviews', on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'place')
