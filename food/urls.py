from rest_framework.routers import DefaultRouter
from django.urls import path,include

from .views import CommetViews,BookTableViews,ContactViews,foodsViews,CategoryViews

router = DefaultRouter()

router.register(r'Comments',CommetViews, basename='commentviews')
router.register(r'contact',ContactViews, basename='contactviews')
router.register(r'BookTable',BookTableViews, basename='BookTableviews')
router.register(r'foods',foodsViews, basename='foodsviews')
router.register(r'Category',CategoryViews, basename='Categoryviews')

urlpatterns = [
    path('', include(router.urls))
]
 