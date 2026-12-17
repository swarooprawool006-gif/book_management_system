from django.contrib import admin
from django.urls import path,include

urlpatterns = [
    path(
        'book_management/',
        include('book_management.urls')
    ),
    path(
        'api/',
        include('book_management.api_urls')
    ),
    path('admin/', admin.site.urls),

]