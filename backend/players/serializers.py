from rest_framework import serializers
from .models import Player, Category
from datetime import date

class PlayerSerializer(serializers.ModelSerializer):
    age = serializers.ReadOnlyField()
    category_name = serializers.CharField(source='category.name', read_only=True)

    class Meta:
        model = Player
        fields = '__all__'

class CategorySerializer(serializers.ModelSerializer):
    coach_name = serializers.CharField(source='coach.username', read_only=True)

    class Meta:
        model = Category
        fields = '__all__'