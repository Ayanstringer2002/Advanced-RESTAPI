from rest_framework import serializers
from .models import Place, Review

class ReviewSerializer(serializers.ModelSerializer):
    user = serializers.CharField(source='user.first_name', read_only=True)

    class Meta:
        model = Review
        fields = ['rating', 'text', 'user', 'created_at']

class PlaceSerializer(serializers.ModelSerializer):
    average_rating = serializers.FloatField(read_only=True)

    class Meta:
        model = Place
        fields = ['id', 'name', 'address', 'average_rating']
