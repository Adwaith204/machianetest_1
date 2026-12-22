from django.db import models

# Create your models here.
class Category(models.Model):
    category_name=models.CharField(max_length=100)
    def __str__(self):
        return self.category_name
class Food(models.Model):
    food_name=models.CharField(max_length=100)
    food_price=models.IntegerField()
    food_category=models.ForeignKey(Category,on_delete=models.CASCADE)
    food_image=models.ImageField(upload_to="food_images/")
    def __str__(self):
        return self.food_name