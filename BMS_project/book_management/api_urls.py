from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .api_view import BooksViewSet

router = DefaultRouter()

router.register(
    'book_managemnet',
    BooksViewSet
)

urlpatterns = [
    path('', include(router.urls))
]