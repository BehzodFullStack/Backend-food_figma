from django.db import models

# Create your models here.


class Comment(models.Model):
    tittle = models.CharField(max_length=255)
    descriptions = models.CharField(max_length=500)
    customer_name = models.CharField(max_length=255)
    customer_img = models.ImageField(upload_to='customer_images')
    created_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.tittle
    
class Category(models.Model):
    name = models.CharField(max_length=255)
    
    def __str__(self):
        return self.name
    
class foods(models.Model):
    name = models.CharField(max_length=255)
    category_name = models.ForeignKey(Category,on_delete=models.CASCADE)
    descriptions = models.CharField(max_length=255)
    image = models.ImageField(upload_to='foods_image')
    price = models.IntegerField()
    created_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.name
    
class BookTable(models.Model):
    data = models.DateField()
    time = models.TimeField()
    name = models.CharField(max_length=255)
    phone = models.CharField(max_length=20)
    
    
    def __str__(self):
        return self.data
    
    
class Contact(models.Model):
    name = models.CharField(max_length=255)
    email = models.CharField(max_length=255)
    massage = models.TextField()