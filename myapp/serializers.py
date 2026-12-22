from rest_framework import serializers
from .models import Category,Food

class FoodSerializer(serializers.ModelSerializer):
    category_name=serializers.CharField(source='food_category.category_name',read_only=True)
    class Meta:
        model=Food
        fields="__all__"

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model=Category
        fields="__all__"
        