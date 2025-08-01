from rest_framework import serializers

from .models import Comment,Contact,BookTable,Category,foods

class CommentSerializers(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = '__all__'
        
class ContactSerializers(serializers.ModelSerializer):
    class Meta:
        model = Contact
        fields = '__all__'
        
class BookTableSerializers(serializers.ModelSerializer):
    class Meta:
        model = BookTable
        fields = '__all__'
        
class CategorySerializers(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'
        
class foodsSerializers(serializers.ModelSerializer):
    class Meta:
        model = foods
        fields = '__all__'
        
