from rest_framework import viewsets
from rest_framework.permissions import IsAdminUser,IsAuthenticated,AllowAny

from .models import Comment,Contact,BookTable,foods,Category
from .serializers import CommentSerializers,ContactSerializers,BookTableSerializers,foodsSerializers,CategorySerializers

class ContactViews(viewsets.ModelViewSet):
    queryset = Contact.objects.all()
    serializer_class = ContactSerializers

class BookTableViews(viewsets.ModelViewSet):
    queryset = BookTable.objects.all()
    serializer_class = BookTableSerializers
    # permission_classes =[AllowAny]
    
class foodsViews(viewsets.ModelViewSet):
    queryset = foods.objects.all()
    serializer_class = foodsSerializers
    

class CategoryViews(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializers
    # permission_classes = [IsAdminUser]

class CommetViews(viewsets.ModelViewSet):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializers
    # parser_classes = [IsAuthenticated]
