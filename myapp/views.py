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

