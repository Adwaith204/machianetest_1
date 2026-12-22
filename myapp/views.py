from django.shortcuts import render
from .models import Category,Food
from .serializers import CategorySerializer,FoodSerializer
from rest_framework.response import Response
from rest_framework.decorators import api_view

# Create your views here.
api_view(['POST'])
def add_category(request):
    category=CategorySerializer(data=request.data)
    if category.is_valid():
        category.save()
        return Response({"message":"Category added successfully"})
    return Response(category.errors)
api_view(['GET'])
def get_category(request):
    category=Category.objects.all()
    category_serializer_obj=CategorySerializer(category,many=True)
    category_json_data=category_serializer_obj.data
    return Response(category_json_data)
api_view(['POST'])
def add_food(request):
    food=FoodSerializer(data=request.data)
    if food.is_valid():
        food.save()
        return Response({"message":"Food added successfully"})
    return Response(food.errors)
api_view(['GET'])
def get_food(request):
    fooddata=Food.objects.all()
    food_serializer_obj=FoodSerializer(fooddata,many=True)
    food_Json_data=food_serializer_obj.data
    return Response(food_Json_data)